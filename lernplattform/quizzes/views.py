from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Quiz, QuizAttempt, QuizAnswer
from .serializers import QuizSerializer, SubmitAnswerSerializer, AttemptResultSerializer


class QuizDetailView(generics.RetrieveAPIView):
    """GET /api/quizzes/<quiz_id>/ — Quiz sorularını getir."""
    queryset = Quiz.objects.prefetch_related("questions__choices")
    serializer_class = QuizSerializer
    permission_classes = (permissions.IsAuthenticated,)


class SubmitQuizView(APIView):
    """
    POST /api/quizzes/<quiz_id>/submit/
    Kullanıcı cevaplarını gönderir, skor hesaplanır.
    """
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request, quiz_id):
        quiz = get_object_or_404(Quiz, pk=quiz_id)

        serializer = SubmitAnswerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        answers = serializer.validated_data["answers"]

        # Skoru hesapla
        correct = sum(1 for a in answers if a["choice"].is_correct)
        total   = quiz.questions.count()
        score   = (correct / total * 100) if total > 0 else 0
        passed  = score >= quiz.pass_score

        # Denemeyi kaydet
        attempt = QuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            score=score,
            passed=passed,
        )

        # Her cevabı kaydet
        QuizAnswer.objects.bulk_create([
            QuizAnswer(attempt=attempt, question=a["question"], choice=a["choice"])
            for a in answers
        ])

        return Response({
            "score":      round(score, 1),
            "passed":     passed,
            "correct":    correct,
            "total":      total,
            "pass_score": quiz.pass_score,
            "attempt_id": attempt.id,
        }, status=status.HTTP_201_CREATED)


class MyAttemptsView(generics.ListAPIView):
    """GET /api/quizzes/my-attempts/ — Geçmiş sınav denemelerim."""
    serializer_class = AttemptResultSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return QuizAttempt.objects.filter(user=self.request.user).select_related("quiz")
