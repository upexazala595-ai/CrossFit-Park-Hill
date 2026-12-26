from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class MembershipPageTests(TestCase):
    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse("membership:index"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response.url)

    def test_authenticated_user_can_open_module_page(self):
        user = get_user_model().objects.create_user(username="testuser", password="StrongPass!123")
        self.client.force_login(user)
        response = self.client.get(reverse("membership:index"))
        self.assertEqual(response.status_code, 200)
