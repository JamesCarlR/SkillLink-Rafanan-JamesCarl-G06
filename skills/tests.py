from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import SkillPost

User = get_user_model()


class SkillTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('testuser', 'test@example.com', 'Password123!')
        self.other = User.objects.create_user('other', 'other@example.com', 'Password123!')
        self.python = SkillPost.objects.create(user=self.user, title='Python basics',
                                               description='Loops and lists', skill_type='TEACH')
        self.guitar = SkillPost.objects.create(user=self.other, title='Guitar',
                                               description='Beginner chords', skill_type='LEARN')
        self.client.login(username='testuser', password='Password123!')
        self.list_url = reverse('skill-list')

    def test_skill_board_login_required(self):
        self.client.logout()
        response = self.client.get(self.list_url)
        self.assertRedirects(response, f'{reverse("accounts:login")}?next={self.list_url}')

    def test_skill_board_shows_all_skills(self):
        response = self.client.get(self.list_url)
        self.assertContains(response, 'Python basics')
        self.assertContains(response, 'Guitar')

    def test_filter_by_type(self):
        response = self.client.get(self.list_url, {'type': 'LEARN'})
        self.assertContains(response, 'Guitar')
        self.assertNotContains(response, 'Python basics')

    def test_search(self):
        response = self.client.get(self.list_url, {'q': 'chords'})
        self.assertContains(response, 'Guitar')
        self.assertNotContains(response, 'Python basics')

    def test_create_skill(self):
        response = self.client.post(reverse('skill-create'), {
            'title': 'Calculus', 'description': 'Limits', 'skill_type': 'LEARN'})
        self.assertRedirects(response, self.list_url)
        self.assertEqual(SkillPost.objects.get(title='Calculus').user, self.user)

    def test_create_requires_fields(self):
        self.client.post(reverse('skill-create'), {'title': '', 'description': '', 'skill_type': 'TEACH'})
        self.assertEqual(SkillPost.objects.count(), 2)

    def test_owner_can_edit(self):
        self.client.post(reverse('skill-update', args=[self.python.pk]), {
            'title': 'Python OOP', 'description': 'Classes', 'skill_type': 'TEACH'})
        self.python.refresh_from_db()
        self.assertEqual(self.python.title, 'Python OOP')

    def test_cannot_edit_someone_elses_skill(self):
        response = self.client.post(reverse('skill-update', args=[self.guitar.pk]), {
            'title': 'Hacked', 'description': 'x', 'skill_type': 'TEACH'})
        self.assertEqual(response.status_code, 403)
        self.guitar.refresh_from_db()
        self.assertEqual(self.guitar.title, 'Guitar')

    def test_owner_can_delete(self):
        self.client.post(reverse('skill-delete', args=[self.python.pk]))
        self.assertFalse(SkillPost.objects.filter(pk=self.python.pk).exists())

    def test_cannot_delete_someone_elses_skill(self):
        response = self.client.post(reverse('skill-delete', args=[self.guitar.pk]))
        self.assertEqual(response.status_code, 403)
        self.assertTrue(SkillPost.objects.filter(pk=self.guitar.pk).exists())

    def test_profile_counts_own_skills(self):
        response = self.client.get(reverse('accounts:profile'))
        self.assertEqual(response.context['teach_count'], 1)
        self.assertEqual(response.context['learn_count'], 0)
