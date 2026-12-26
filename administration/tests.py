from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AdministrationPermissionTests(TestCase):
    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse("administration:index"))
        self.assertRedirects(response, f"/accounts/login/?next={reverse('administration:index')}")

    def test_regular_user_is_denied(self):
        user = get_user_model().objects.create_user(username="member", password="StrongPass!123")
        self.client.force_login(user)
        response = self.client.get(reverse("administration:index"))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith("/accounts/login/?next="))

    def test_staff_user_can_access(self):
        staff = get_user_model().objects.create_user(username="staff", password="StrongPass!123", is_staff=True)
        self.client.force_login(staff)
        response = self.client.get(reverse("administration:index"))
        self.assertEqual(response.status_code, 200)
