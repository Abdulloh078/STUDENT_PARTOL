"""
courses/views.py — course_list va course_create (TZ 5, 8-bo'limlar)
[QADAM 8 - bajarildi]
"""
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Course


@login_required
def course_list(request):
    """Login qilgan har qanday user kurslarni ko'radi (TZ 8)."""
    courses = Course.objects.all().order_by('-created_at')
    return render(request, 'courses/course_list.html', {'courses': courses})


@permission_required('courses.add_course', raise_exception=True)   # TZ 5!
def course_create(request):
    """Faqat ruxsati bor user (Teacher) kurs qo'sha oladi."""
    if request.method == 'POST':
        Course.objects.create(
            title=request.POST['title'],
            description=request.POST.get('description', ''),
            created_by=request.user,       # kim yaratdi
        )
        return redirect('course_list')
    return render(request, 'courses/course_form.html')
