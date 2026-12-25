from django.db import models
from django.urls import reverse


class Student(models.Model):
    """A student record managed through the CRUD interface."""

    class Gender(models.TextChoices):
        MALE = "Male", "Male"
        FEMALE = "Female", "Female"
        OTHER = "Other", "Other"

    class Course(models.TextChoices):
        BSC_AI = "B.Sc. Artificial Intelligence", "B.Sc. Artificial Intelligence"
        BCA = "BCA", "BCA"
        BTECH_CSE = "B.Tech Computer Science", "B.Tech Computer Science"
        BTECH_AIDS = "B.Tech AI & DS", "B.Tech AI & DS"
        MCA = "MCA", "MCA"
        MSC_CS = "M.Sc. Computer Science", "M.Sc. Computer Science"

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    gender = models.CharField(max_length=10, choices=Gender.choices)
    date_of_birth = models.DateField()
    course = models.CharField(max_length=60, choices=Course.choices)
    year = models.PositiveSmallIntegerField(
        choices=[(1, "1st Year"), (2, "2nd Year"), (3, "3rd Year"), (4, "4th Year")]
    )
    address = models.TextField(blank=True)
    admission_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["first_name", "last_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.course})"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse("student_detail", kwargs={"pk": self.pk})
