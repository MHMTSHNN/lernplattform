from django.db import models
from django.conf import settings
from courses.models import Lesson


class Quiz(models.Model):
    """Ders sonu sınavı."""
    lesson      = models.OneToOneField(Lesson, on_delete=models.CASCADE, related_name="quiz")
    title       = models.CharField(max_length=200)
    pass_score  = models.PositiveIntegerField(default=70)  # geçme notu (%)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Quiz: {self.title}"


class Question(models.Model):
    quiz        = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name="questions")
    text        = models.TextField()
    explanation = models.TextField(blank=True)  # doğru cevap açıklaması
    order       = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.text[:80]


class Choice(models.Model):
    """Soru seçeneği."""
    question   = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="choices")
    text       = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"{'✅' if self.is_correct else '❌'} {self.text[:60]}"


class QuizAttempt(models.Model):
    """Kullanıcının sınav denemesi."""
    user        = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="quiz_attempts")
    quiz        = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name="attempts")
    score       = models.FloatField(default=0)   # 0-100 arası yüzde
    passed      = models.BooleanField(default=False)
    attempted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-attempted_at"]

    def __str__(self):
        return f"{self.user} — {self.quiz.title} — {self.score:.0f}%"


class QuizAnswer(models.Model):
    """Kullanıcının deneme sırasında verdiği cevap."""
    attempt  = models.ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name="answers")
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice   = models.ForeignKey(Choice, on_delete=models.CASCADE)

    def is_correct(self):
        return self.choice.is_correct
