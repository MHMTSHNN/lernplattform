from rest_framework import serializers
from .models import Category, Course, Module, Lesson, Enrollment
from users.serializers import UserSerializer


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model  = Category
        fields = "__all__"


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Lesson
        fields = ("id", "title", "lesson_type", "content", "video_url",
                  "duration_minutes", "order", "is_free_preview")


class ModuleSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)

    class Meta:
        model  = Module
        fields = ("id", "title", "order", "lessons")


class CourseListSerializer(serializers.ModelSerializer):
    """Kurs listesi için hafif serializer."""
    category   = CategorySerializer(read_only=True)
    instructor = UserSerializer(read_only=True)
    total_lessons  = serializers.ReadOnlyField()
    total_duration = serializers.ReadOnlyField()

    class Meta:
        model  = Course
        fields = ("id", "title", "slug", "description", "category",
                  "instructor", "level", "thumbnail", "is_published",
                  "total_lessons", "total_duration", "created_at")


class CourseDetailSerializer(CourseListSerializer):
    """Kurs detayı — modüller ve dersler dahil."""
    modules = ModuleSerializer(many=True, read_only=True)

    class Meta(CourseListSerializer.Meta):
        fields = CourseListSerializer.Meta.fields + ("modules",)


class CourseWriteSerializer(serializers.ModelSerializer):
    """Kurs oluşturma ve güncelleme."""
    class Meta:
        model  = Course
        fields = ("title", "slug", "description", "category",
                  "level", "thumbnail", "is_published")

    def create(self, validated_data):
        validated_data["instructor"] = self.context["request"].user
        return super().create(validated_data)


class EnrollmentSerializer(serializers.ModelSerializer):
    course = CourseListSerializer(read_only=True)

    class Meta:
        model  = Enrollment
        fields = ("id", "course", "enrolled_at")
