from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from skills.models import SkillPost

from .decorators import role_required
from .forms import ProfileForm, RegisterForm
from .models import User


def home(request):
    """Landing page for visitors. Logged-in users go straight to their dashboard."""
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    context = {
        'skill_count': SkillPost.objects.count(),
        'student_count': User.objects.filter(role=User.Role.STUDENT).count(),
    }
    return render(request, 'home.html', context)


def register(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')

    form = RegisterForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created! You can now log in.')
            return redirect('accounts:login')
        messages.error(request, 'Please fix the errors below.')
    return render(request, 'accounts/register.html', {'form': form})


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def form_valid(self, form):
        user = form.get_user()
        messages.success(self.request, f'Welcome back, {user.first_name or user.username}!')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Invalid username or password.')
        return super().form_invalid(form)


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('accounts:login')


@login_required
def dashboard(request):
    """Sends each user to the dashboard for their role."""
    if request.user.role == User.Role.ADMIN:
        return redirect('accounts:admin_dashboard')
    return redirect('accounts:student_dashboard')


def skill_counts(user):
    """How many skills a user can teach and wants to learn."""
    mine = SkillPost.objects.filter(user=user)
    return {
        'teach_count': mine.filter(skill_type='TEACH').count(),
        'learn_count': mine.filter(skill_type='LEARN').count(),
    }


@role_required(User.Role.STUDENT)
def student_dashboard(request):
    context = skill_counts(request.user)
    context['board_count'] = SkillPost.objects.count()
    context['latest_skills'] = SkillPost.objects.select_related('user').order_by('-created_at')[:3]
    return render(request, 'accounts/student_dashboard.html', context)


@role_required(User.Role.ADMIN)
def admin_dashboard(request):
    context = {
        'total_users': User.objects.count(),
        'total_students': User.objects.filter(role=User.Role.STUDENT).count(),
        'total_admins': User.objects.filter(role=User.Role.ADMIN).count(),
        'total_skills': SkillPost.objects.count(),
        'recent_users': User.objects.order_by('-date_joined')[:10],
    }
    return render(request, 'accounts/admin_dashboard.html', context)


@login_required
def profile(request):
    # always the logged-in user, there is no id in the URL
    context = skill_counts(request.user)
    context['my_skills'] = SkillPost.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'accounts/profile.html', context)


@login_required
def profile_edit(request):
    form = ProfileForm(request.POST or None, request.FILES or None, instance=request.user)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('accounts:profile')
        messages.error(request, 'Please fix the errors below.')
    return render(request, 'accounts/profile_edit.html', {'form': form})
