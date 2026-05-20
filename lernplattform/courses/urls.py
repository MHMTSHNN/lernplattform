from django.urls import path
from .views import (
    CategoryListView,
    CourseListView, CourseDetailView,
    ModuleListView,
    LessonListView, LessonDetailView,
    EnrollView, MyEnrollmentsView,
)

urlpatterns = [
    # Categories
    path("categories/",                             CategoryListView.as_view(),   name="category-list"),

    # Courses
    path("",                                        CourseListView.as_view(),     name="course-list"),
    path("<slug:slug>/",                            CourseDetailView.as_view(),   name="course-detail"),
    path("<slug:course_slug>/enroll/",              EnrollView.as_view(),         name="course-enroll"),
    path("my-enrollments/",                         MyEnrollmentsView.as_view(),  name="my-enrollments"),

    # Modules
    path("<slug:course_slug>/modules/",             ModuleListView.as_view(),     name="module-list"),

    # Lessons
    path("modules/<int:module_id>/lessons/",        LessonListView.as_view(),     name="lesson-list"),
    path("lessons/<int:pk>/",                       LessonDetailView.as_view(),   name="lesson-detail"),
]
