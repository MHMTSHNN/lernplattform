from django.db import models
from django.conf import settings
from courses.models import Lesson, Course


class LessonProgress(models.Model):
    """Kullanıcının bir dersi tamamlayıp tamamlamadığı."""
    user         = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lesson_progress")
    lesson       = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="progress")
    completed    = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "lesson")

    def __str__(self):
        return f"{self.user} — {self.lesson.title} — {'✅' if self.completed else '⬜'}"
