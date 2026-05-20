from django.urls import path
from .views import MarkLessonCompleteView, CourseProgressView

urlpatterns = [
    path("lessons/<int:lesson_id>/complete/", MarkLessonCompleteView.as_view(), name="lesson-complete"),
    path("courses/<slug:course_slug>/",        CourseProgressView.as_view(),     name="course-progress"),
]
