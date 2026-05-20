from django.db import models
from django.conf import settings


class Category(models.Model):
    """Kurs kategorisi: Tıp, Acil Tıp, Hemşirelik ..."""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, blank=True)  # örn: "🩺"

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Course(models.Model):
    """Ana kurs — birden fazla modül içerir."""

    class Level(models.TextChoices):
        BEGINNER     = "beginner",     "Başlangıç"
        INTERMEDIATE = "intermediate", "Orta"
        ADVANCED     = "advanced",     "İleri"

    title       = models.CharField(max_length=200)
    slug        = models.SlugField(unique=True)
    description = models.TextField()
    category    = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="courses")
    instructor  = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="courses_taught")
    level       = models.CharField(max_length=15, choices=Level.choices, default=Level.BEGINNER)
    thumbnail   = models.ImageField(upload_to="thumbnails/", null=True, blank=True)
    is_published = models.BooleanField(default=False)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    @property
    def total_lessons(self):
        return Lesson.objects.filter(module__course=self).count()

    @property
    def total_duration(self):
        from django.db.models import Sum
        result = Lesson.objects.filter(module__course=self).aggregate(Sum("duration_minutes"))
        return result["duration_minutes__sum"] or 0


class Enrollment(models.Model):
    """Öğrencinin kursa kaydı."""
    user        = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="enrollments")
    course      = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "course")

    def __str__(self):
        return f"{self.user} → {self.course}"


class Module(models.Model):
    """Kurs içindeki bölüm."""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="modules")
    title  = models.CharField(max_length=200)
    order  = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.course.title} | {self.title}"


class Lesson(models.Model):
    """Modül içindeki ders."""

    class LessonType(models.TextChoices):
        VIDEO    = "video",    "Video"
        TEXT     = "text",     "Metin"
        DOCUMENT = "document", "Döküman"

    module           = models.ForeignKey(Module, on_delete=models.CASCADE, related_name="lessons")
    title            = models.CharField(max_length=200)
    lesson_type      = models.CharField(max_length=10, choices=LessonType.choices, default=LessonType.TEXT)
    content          = models.TextField(blank=True)  # Metin dersleri için
    video_url        = models.URLField(blank=True)   # Video dersleri için
    duration_minutes = models.PositiveIntegerField(default=0)
    order            = models.PositiveIntegerField(default=0)
    is_free_preview  = models.BooleanField(default=False)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.module.title} | {self.title}"
