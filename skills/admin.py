from django.contrib import admin

from .models import SkillPost


@admin.register(SkillPost)
class SkillPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'skill_type', 'user', 'created_at')
    list_filter = ('skill_type',)
    search_fields = ('title', 'description', 'user__username')
