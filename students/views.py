from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


@login_required
def dashboard(request):
    """Home page with summary counts and the most recent students."""
    students = Student.objects.all()
    context = {
        "total_students": students.count(),
        "active_students": students.filter(is_active=True).count(),
        "inactive_students": students.filter(is_active=False).count(),
        "total_courses": students.values("course").distinct().count(),
        "course_counts": students.values("course")
        .annotate(total=Count("id"))
        .order_by("-total"),
        "recent_students": students.order_by("-created_at")[:5],
    }
    return render(request, "students/dashboard.html", context)


@login_required
def student_list(request):
    """List students with search (name / email / phone / course) and course filter."""
    students = Student.objects.all()
    query = request.GET.get("q", "").strip()
    course = request.GET.get("course", "").strip()

    if query:
        students = students.filter(
            Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(email__icontains=query)
            | Q(phone__icontains=query)
            | Q(course__icontains=query)
        )
    if course:
        students = students.filter(course=course)

    context = {
        "students": students,
        "query": query,
        "selected_course": course,
        "courses": Student.Course.choices,
    }
    return render(request, "students/student_list.html", context)


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "students/student_detail.html", {"student": student})


@login_required
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Student {student.full_name} added successfully.")
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(
        request,
        "students/student_form.html",
        {"form": form, "title": "Add Student", "button_text": "Add Student"},
    )


@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f"Student {student.full_name} updated successfully.")
            return redirect("student_detail", pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(
        request,
        "students/student_form.html",
        {"form": form, "title": "Edit Student", "button_text": "Save Changes"},
    )


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        name = student.full_name
        student.delete()
        messages.success(request, f"Student {name} deleted successfully.")
        return redirect("student_list")
    return render(
        request, "students/student_confirm_delete.html", {"student": student}
    )
