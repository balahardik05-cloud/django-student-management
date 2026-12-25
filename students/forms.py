from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    """Form used for both adding and editing a student."""

    class Meta:
        model = Student
        fields = [
            "first_name",
            "last_name",
            "email",
            "phone",
            "gender",
            "date_of_birth",
            "course",
            "year",
            "address",
            "is_active",
        ]
        widgets = {
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
            "address": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        digits = phone.replace("+", "").replace(" ", "").replace("-", "")
        if not digits.isdigit() or not (10 <= len(digits) <= 13):
            raise forms.ValidationError("Enter a valid phone number (10-13 digits).")
        return phone
