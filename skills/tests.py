from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()

class SkillTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='Password123!',
            role='student'
        )
        self.client.login(username='testuser', password='Password123!')
        
        self.skill_list_url = reverse('skill-list')
        self.skill_create_url = reverse('skill-create')

    def test_skill_board_login_required(self):
        self.client.logout()
        response = self.client.get(self.skill_list_url)
        self.assertRedirects(response, f'{reverse("accounts:login")}?next={self.skill_list_url}')

    def test_skill_board_loads(self):
        response = self.client.get(self.skill_list_url)
        self.assertEqual(response.status_code, 200)

    def test_skill_create_page_loads(self):
        response = self.client.get(self.skill_create_url)
        self.assertEqual(response.status_code, 200)