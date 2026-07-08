from rest_framework import generics
from .models import Course
from .serializers import CourseSerializer


class CourseListCreateAPI(generics.ListCreateAPIView):
    """
    GET  -> barcha kurslar ro'yxati (JSON)
    POST -> yangi kurs qo'shish
    """
    queryset = Course.objects.all().order_by('-created_at')
    serializer_class = CourseSerializer

    def perform_create(self, serializer):
        # kurs qo'shilganda created_by'ni avtomatik joriy user qilamiz
        serializer.save(created_by=self.request.user)


class CourseDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    -> bitta kurs
    PUT/PATCH -> o'zgartirish
    DELETE -> o'chirish
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer