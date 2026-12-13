from django import forms

from .models import SkillPost


class SkillPostForm(forms.ModelForm):
    # two big buttons instead of a dropdown (styled by .choices in style.css)
    skill_type = forms.ChoiceField(label='This post is for', choices=SkillPost.SKILL_TYPES,
                                   widget=forms.RadioSelect(attrs={'class': 'choices'}))

    class Meta:
        model = SkillPost
        fields = ['skill_type', 'title', 'description']
        labels = {'title': 'Skill'}
        widgets = {
            'title': forms.TextInput(attrs={'class': 'input', 'placeholder': 'e.g. Python basics, guitar, calculus'}),
            'description': forms.Textarea(attrs={'class': 'input', 'rows': 5,
                                                 'placeholder': 'What exactly, and when are you free?'}),
        }
