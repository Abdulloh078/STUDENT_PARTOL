from rest_framework import serializers
from .models import Course


class CourseSerializer(serializers.ModelSerializer):
    # created_by'ni ID emas, username ko'rinishida chiqaramiz (o'qishga qulay):
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'description',
                  'created_by', 'created_at', 'updated_at']
        read_only_fields = ['created_by', 'created_at', 'updated_at']