from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountTests(TestCase):
    def test_user_can_register(self):
        response = self.client.post(
            reverse('accounts:register'),
            {
                'username': 'new-user',
                'password1': 'A secure test password 123!',
                'password2': 'A secure test password 123!',
            },
        )

        self.assertRedirects(response, reverse('accounts:login'))
        self.assertTrue(User.objects.filter(username='new-user').exists())

    def test_user_can_log_in_and_reach_dashboard(self):
        User.objects.create_user(username='tester', password='A secure test password 123!')

        response = self.client.post(
            reverse('accounts:login'),
            {
                'username': 'tester',
                'password': 'A secure test password 123!',
            },
        )

        self.assertRedirects(response, reverse('accounts:dashboard'))
        dashboard = self.client.get(reverse('accounts:dashboard'))
        self.assertContains(dashboard, 'Welcome, tester.')

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('accounts:dashboard'))

        self.assertRedirects(
            response,
            f"{reverse('accounts:login')}?next={reverse('accounts:dashboard')}",
        )
