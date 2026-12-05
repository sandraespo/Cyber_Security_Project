from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Entry


class JournalTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='writer',
            password='A secure test password 123!',
        )
        self.other_user = User.objects.create_user(
            username='other-writer',
            password='A secure test password 123!',
        )
        self.client.force_login(self.user)

    def test_user_can_create_entry(self):
        response = self.client.post(
            reverse('journal:entry_create'),
            {'title': 'First entry', 'content': 'Private thoughts'},
        )

        entry = Entry.objects.get(title='First entry')
        self.assertEqual(entry.author, self.user)
        self.assertRedirects(
            response,
            reverse('journal:entry_detail', kwargs={'pk': entry.pk}),
        )

    def test_user_sees_only_own_entries(self):
        own_entry = Entry.objects.create(
            author=self.user,
            title='My entry',
            content='Mine',
        )
        other_entry = Entry.objects.create(
            author=self.other_user,
            title='Other entry',
            content='Private',
        )

        response = self.client.get(reverse('journal:entry_list'))

        self.assertContains(response, own_entry.title)
        self.assertNotContains(response, other_entry.title)

    def test_user_cannot_view_other_users_entry(self):
        other_entry = Entry.objects.create(
            author=self.other_user,
            title='Other entry',
            content='Private',
        )

        response = self.client.get(
            reverse('journal:entry_detail', kwargs={'pk': other_entry.pk}),
        )

        self.assertEqual(response.status_code, 404)
