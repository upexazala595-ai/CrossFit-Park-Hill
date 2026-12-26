from datetime import timedelta
from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from classes.models import GymClass
from .models import Reservation


class ReservationsPageTests(TestCase):
    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse("reservations:index"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response.url)

    def test_authenticated_user_can_open_module_page(self):
        user = get_user_model().objects.create_user(username="testuser", password="StrongPass!123")
        self.client.force_login(user)
        response = self.client.get(reverse("reservations:index"))
        self.assertEqual(response.status_code, 200)

    def test_duplicate_member_class_reservation_is_rejected_by_database(self):
        user = get_user_model().objects.create_user(username="member", password="StrongPass!123")
        gym_class = GymClass.objects.create(
            name="Foundations", capacity=12,
            starts_at=timezone.now() + timedelta(days=1),
            ends_at=timezone.now() + timedelta(days=1, minutes=60),
        )
        Reservation.objects.create(member=user, gym_class=gym_class)
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Reservation.objects.create(member=user, gym_class=gym_class)
