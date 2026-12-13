from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import SkillPostForm
from .models import SkillPost


class OwnerOnlyMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Only the student who posted a skill can edit or delete it."""

    def test_func(self):
        return self.get_object().user == self.request.user


# READ: list all skills, with an optional teach/learn filter and a search box
class SkillListView(LoginRequiredMixin, ListView):
    template_name = 'skills/skill_list.html'
    context_object_name = 'skills'

    def get_queryset(self):
        skills = SkillPost.objects.select_related('user').order_by('-created_at')
        self.type = self.request.GET.get('type', '')
        self.q = self.request.GET.get('q', '').strip()
        if self.type in ('TEACH', 'LEARN'):
            skills = skills.filter(skill_type=self.type)
        if self.q:
            skills = skills.filter(Q(title__icontains=self.q) | Q(description__icontains=self.q))
        return skills

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['type'] = self.type
        context['q'] = self.q
        return context


# CREATE: post a new skill
class SkillCreateView(LoginRequiredMixin, CreateView):
    model = SkillPost
    form_class = SkillPostForm
    template_name = 'skills/skill_form.html'
    success_url = reverse_lazy('skill-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, 'Your skill is now on the board.')
        return super().form_valid(form)


# UPDATE: edit your own skill
class SkillUpdateView(OwnerOnlyMixin, UpdateView):
    model = SkillPost
    form_class = SkillPostForm
    template_name = 'skills/skill_form.html'
    success_url = reverse_lazy('skill-list')

    def form_valid(self, form):
        messages.success(self.request, 'Skill updated.')
        return super().form_valid(form)


# DELETE: remove your own skill
class SkillDeleteView(OwnerOnlyMixin, DeleteView):
    model = SkillPost
    template_name = 'skills/skill_confirm_delete.html'
    success_url = reverse_lazy('skill-list')

    def form_valid(self, form):
        messages.success(self.request, 'Skill deleted.')
        return super().form_valid(form)
