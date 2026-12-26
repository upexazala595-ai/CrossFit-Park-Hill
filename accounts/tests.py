from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


User = get_user_model()


class RegistrationTests(TestCase):
    def test_valid_registration_creates_user_and_logs_in(self):
        response = self.client.post(reverse("accounts:register"), {
            "username": "newmember", "first_name": "New", "last_name": "Member",
            "email": "new@example.com", "password1": "StrongPass!12345", "password2": "StrongPass!12345",
        })
        self.assertRedirects(response, reverse("core:dashboard"))
        user = User.objects.get(username="newmember")
        self.assertTrue(user.check_password("StrongPass!12345"))
        self.assertEqual(user.email, "new@example.com")
        self.assertTrue(self.client.session.get("_auth_user_id"))

    def test_duplicate_username_is_rejected(self):
        User.objects.create_user(username="existing", password="StrongPass!123")
        response = self.client.post(reverse("accounts:register"), {
            "username": "existing", "first_name": "Test", "email": "other@example.com",
            "password1": "StrongPass!12345", "password2": "StrongPass!12345",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "A user with that username already exists.")
        self.assertEqual(User.objects.filter(username="existing").count(), 1)

    def test_duplicate_email_is_rejected_case_insensitively(self):
        User.objects.create_user(username="existing", email="same@example.com", password="StrongPass!123")
        response = self.client.post(reverse("accounts:register"), {
            "username": "another", "first_name": "Test", "email": "SAME@example.com",
            "password1": "StrongPass!12345", "password2": "StrongPass!12345",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "An account with this email already exists.")
        self.assertFalse(User.objects.filter(username="another").exists())

    def test_mismatched_passwords_are_rejected(self):
        response = self.client.post(reverse("accounts:register"), {
            "username": "mismatch", "first_name": "Test", "email": "mismatch@example.com",
            "password1": "StrongPass!12345", "password2": "DifferentPass!12345",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The two password fields didn’t match.")
        self.assertFalse(User.objects.filter(username="mismatch").exists())

    def test_invalid_email_is_rejected(self):
        response = self.client.post(reverse("accounts:register"), {
            "username": "bademail", "first_name": "Test", "email": "invalid-email",
            "password1": "StrongPass!12345", "password2": "StrongPass!12345",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid email address.")
        self.assertFalse(User.objects.filter(username="bademail").exists())

    def test_missing_required_registration_fields_are_rejected(self):
        response = self.client.post(reverse("accounts:register"), {"username": "incomplete"})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="incomplete").exists())

    def test_common_weak_password_is_rejected(self):
        response = self.client.post(reverse("accounts:register"), {
            "username": "weakpass", "first_name": "Test", "email": "weak@example.com",
            "password1": "password123", "password2": "password123",
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="weakpass").exists())


class AuthenticationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="member", password="StrongPass!123")

    def test_valid_login(self):
        response = self.client.post(reverse("accounts:login"), {"username": "member", "password": "StrongPass!123"})
        self.assertRedirects(response, reverse("core:dashboard"))

    def test_invalid_login_does_not_authenticate(self):
        response = self.client.post(reverse("accounts:login"), {"username": "member", "password": "wrong"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Please enter a correct username and password")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout_requires_post_and_ends_session(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(response, reverse("core:home"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout_get_is_not_allowed(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("accounts:logout"))
        self.assertEqual(response.status_code, 405)
