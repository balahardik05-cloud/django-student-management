from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentCrudTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="admin", password="test-pass-123")
        self.student = Student.objects.create(
            first_name="Arun",
            last_name="Kumar",
            email="arun@example.com",
            phone="9876543210",
            gender="Male",
            date_of_birth=date(2004, 5, 10),
            course="BCA",
            year=2,
        )

    def test_login_required(self):
        response = self.client.get(reverse("dashboard"))
        self.assertRedirects(response, "/login/?next=/")

    def test_dashboard_counts(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["total_students"], 1)

    def test_search_students(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("student_list"), {"q": "arun"})
        self.assertContains(response, "Arun Kumar")
        response = self.client.get(reverse("student_list"), {"q": "nobody"})
        self.assertNotContains(response, "Arun Kumar")

    def test_create_student(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("student_create"),
            {
                "first_name": "Priya",
                "last_name": "Sharma",
                "email": "priya@example.com",
                "phone": "9123456780",
                "gender": "Female",
                "date_of_birth": "2005-01-15",
                "course": "MCA",
                "year": 1,
                "address": "Chennai",
                "is_active": "on",
            },
        )
        self.assertRedirects(response, reverse("student_list"))
        self.assertTrue(Student.objects.filter(email="priya@example.com").exists())

    def test_update_and_delete_student(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("student_update", args=[self.student.pk]),
            {
                "first_name": "Arun",
                "last_name": "Kumar",
                "email": "arun@example.com",
                "phone": "9000000001",
                "gender": "Male",
                "date_of_birth": "2004-05-10",
                "course": "BCA",
                "year": 3,
                "address": "",
                "is_active": "on",
            },
        )
        self.assertRedirects(
            response, reverse("student_detail", args=[self.student.pk])
        )
        self.student.refresh_from_db()
        self.assertEqual(self.student.year, 3)

        response = self.client.post(
            reverse("student_delete", args=[self.student.pk])
        )
        self.assertRedirects(response, reverse("student_list"))
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())
