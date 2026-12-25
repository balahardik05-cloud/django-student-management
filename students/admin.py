from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "email",
        "phone",
        "course",
        "year",
        "is_active",
        "admission_date",
    )
    list_filter = ("course", "year", "gender", "is_active")
    search_fields = ("first_name", "last_name", "email", "phone")
    ordering = ("first_name", "last_name")
    readonly_fields = ("admission_date", "created_at", "updated_at")

    @admin.display(description="Name")
    def full_name(self, obj):
        return obj.full_name
