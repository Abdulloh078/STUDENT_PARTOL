"""
courses/urls.py — kurs manzillari (TZ 8-bo'lim)  [QADAM 8 - bajarildi]
"""
from django.urls import path
from . import views
from . import api_views          # <-- qo'shing

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('create/', views.course_create, name='course_create'),

    # ===== API (yangi) =====
    path('api/courses/',
         api_views.CourseListCreateAPI.as_view(),
         name='api_course_list'),
    path('api/courses/<int:pk>/',
         api_views.CourseDetailAPI.as_view(),
         name='api_course_detail'),
]