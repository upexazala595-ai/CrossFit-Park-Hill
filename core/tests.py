from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage


class PublicPageTests(TestCase):
    def test_public_pages_render(self):
        for name in ("core:home", "core:about", "core:contact"):
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_dashboard_redirects_anonymous_user_to_login(self):
        response = self.client.get(reverse("core:dashboard"))
        self.assertRedirects(response, f"{reverse('accounts:login')}?next={reverse('core:dashboard')}")

    def test_authenticated_user_can_open_dashboard(self):
        user = get_user_model().objects.create_user(username="member1", password="StrongPass!123")
        self.client.force_login(user)
        response = self.client.get(reverse("core:dashboard"))
        self.assertEqual(response.status_code, 200)


class ContactFormTests(TestCase):
    def test_valid_contact_message_is_saved(self):
        response = self.client.post(reverse("core:contact"), {
            "name": "Test Member", "email": "member@example.com",
            "subject": "Membership question", "message": "Please share the class schedule.",
        })
        self.assertRedirects(response, reverse("core:contact"))
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.get().email, "member@example.com")

    def test_invalid_contact_submission_is_not_saved(self):
        response = self.client.post(reverse("core:contact"), {
            "name": "", "email": "not-an-email", "subject": "", "message": "",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "This field is required.")
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_contact_form_rejects_invalid_email(self):
        response = self.client.post(reverse("core:contact"), {
            "name": "Test", "email": "bad-email", "subject": "Question", "message": "Hello",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid email address.")
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_contact_post_requires_csrf_token(self):
        from django.test import Client
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.get(reverse("core:contact"))
        response = csrf_client.post(reverse("core:contact"), {
            "name": "Test", "email": "test@example.com", "subject": "Question", "message": "Hello",
        })
        self.assertEqual(response.status_code, 403)
        self.assertEqual(ContactMessage.objects.count(), 0)
