from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, status
from django.shortcuts import get_object_or_404
from django.utils import timezone
from courses.models import Lesson, Course, Enrollment
from .models import LessonProgress


class MarkLessonCompleteView(APIView):
    """
    POST /api/progress/lessons/<lesson_id>/complete/
    Dersi tamamlandı olarak işaretle.
    """
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request, lesson_id):
        lesson = get_object_or_404(Lesson, pk=lesson_id)

        progress, created = LessonProgress.objects.get_or_create(
            user=request.user, lesson=lesson
        )

        if not progress.completed:
            progress.completed    = True
            progress.completed_at = timezone.now()
            progress.save()

        return Response({
            "lesson_id":    lesson.id,
            "completed":    True,
            "completed_at": progress.completed_at,
        })


class CourseProgressView(APIView):
    """
    GET /api/progress/courses/<course_slug>/
    Kullanıcının bir kursdaki ilerleme yüzdesi.
    """
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request, course_slug):
        course = get_object_or_404(Course, slug=course_slug)

        # Kursa kayıtlı mı?
        enrolled = Enrollment.objects.filter(user=request.user, course=course).exists()
        if not enrolled:
            return Response({"detail": "Bu kursa kayıtlı değilsin."}, status=status.HTTP_403_FORBIDDEN)

        from courses.models import Lesson
        total_lessons = Lesson.objects.filter(module__course=course).count()
        completed     = LessonProgress.objects.filter(
            user=request.user,
            lesson__module__course=course,
            completed=True,
        ).count()

        percentage = (completed / total_lessons * 100) if total_lessons > 0 else 0

        return Response({
            "course":          course.title,
            "total_lessons":   total_lessons,
            "completed":       completed,
            "percentage":      round(percentage, 1),
            "finished":        percentage == 100,
        })
