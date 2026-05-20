from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Course, Category, Module, Lesson, Enrollment
from .serializers import (
    CourseListSerializer, CourseDetailSerializer, CourseWriteSerializer,
    CategorySerializer, ModuleSerializer, LessonSerializer, EnrollmentSerializer,
)


class IsTeacherOrReadOnly(permissions.BasePermission):
    """Sadece eğitmenler yazabilir, herkes okuyabilir."""
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.is_teacher()

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        # Sadece kendi kursunu düzenleyebilir
        instructor = getattr(obj, "instructor", getattr(obj, "course", None))
        if hasattr(instructor, "instructor"):
            instructor = instructor.instructor
        return instructor == request.user


# ── Category ────────────────────────────────────────────
class CategoryListView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = (IsTeacherOrReadOnly,)


# ── Course ───────────────────────────────────────────────
class CourseListView(generics.ListCreateAPIView):
    """GET: tüm yayınlanmış kurslar | POST: yeni kurs oluştur."""
    permission_classes = (IsTeacherOrReadOnly,)

    def get_queryset(self):
        qs = Course.objects.select_related("category", "instructor")
        if not (self.request.user.is_authenticated and self.request.user.is_teacher()):
            qs = qs.filter(is_published=True)
        # Filtreleme
        category = self.request.query_params.get("category")
        level    = self.request.query_params.get("level")
        search   = self.request.query_params.get("search")
        if category:
            qs = qs.filter(category__slug=category)
        if level:
            qs = qs.filter(level=level)
        if search:
            qs = qs.filter(title__icontains=search)
        return qs

    def get_serializer_class(self):
        if self.request.method == "POST":
            return CourseWriteSerializer
        return CourseListSerializer


class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    """GET: kurs detayı | PUT/PATCH/DELETE: eğitmen işlemleri."""
    queryset = Course.objects.prefetch_related("modules__lessons")
    lookup_field = "slug"
    permission_classes = (IsTeacherOrReadOnly,)

    def get_serializer_class(self):
        if self.request.method in ("PUT", "PATCH"):
            return CourseWriteSerializer
        return CourseDetailSerializer


# ── Module ───────────────────────────────────────────────
class ModuleListView(generics.ListCreateAPIView):
    serializer_class = ModuleSerializer
    permission_classes = (IsTeacherOrReadOnly,)

    def get_queryset(self):
        return Module.objects.filter(course__slug=self.kwargs["course_slug"])

    def perform_create(self, serializer):
        course = get_object_or_404(Course, slug=self.kwargs["course_slug"])
        serializer.save(course=course)


# ── Lesson ───────────────────────────────────────────────
class LessonListView(generics.ListCreateAPIView):
    serializer_class = LessonSerializer
    permission_classes = (IsTeacherOrReadOnly,)

    def get_queryset(self):
        return Lesson.objects.filter(module_id=self.kwargs["module_id"])

    def perform_create(self, serializer):
        module = get_object_or_404(Module, pk=self.kwargs["module_id"])
        serializer.save(module=module)


class LessonDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = (IsTeacherOrReadOnly,)


# ── Enrollment ───────────────────────────────────────────
class EnrollView(generics.CreateAPIView):
    """POST /api/courses/<slug>/enroll/ — kursa kayıt ol."""
    permission_classes = (permissions.IsAuthenticated,)

    def create(self, request, *args, **kwargs):
        course = get_object_or_404(Course, slug=self.kwargs["course_slug"], is_published=True)
        enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
        if not created:
            return Response({"detail": "Zaten kayıtlısın."}, status=status.HTTP_200_OK)
        return Response(EnrollmentSerializer(enrollment).data, status=status.HTTP_201_CREATED)


class MyEnrollmentsView(generics.ListAPIView):
    """GET /api/courses/my-enrollments/ — kayıtlı olduğum kurslar."""
    serializer_class = EnrollmentSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Enrollment.objects.filter(user=self.request.user).select_related("course")
