from rest_framework import serializers
from .models import Quiz, Question, Choice, QuizAttempt, QuizAnswer


class ChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Choice
        fields = ("id", "text")  # is_correct gönderilmez!


class QuestionSerializer(serializers.ModelSerializer):
    choices = ChoiceSerializer(many=True, read_only=True)

    class Meta:
        model  = Question
        fields = ("id", "text", "order", "choices")


class QuizSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True, read_only=True)

    class Meta:
        model  = Quiz
        fields = ("id", "title", "pass_score", "questions")


# ── Sınav cevabı gönderme ────────────────────────────────
class SubmitAnswerSerializer(serializers.Serializer):
    """
    Kullanıcı sınavı gönderir:
    { "answers": [{"question": 1, "choice": 3}, ...] }
    """
    class AnswerItem(serializers.Serializer):
        question = serializers.PrimaryKeyRelatedField(queryset=Question.objects.all())
        choice   = serializers.PrimaryKeyRelatedField(queryset=Choice.objects.all())

    answers = AnswerItem(many=True)

    def validate(self, data):
        for item in data["answers"]:
            if item["choice"].question != item["question"]:
                raise serializers.ValidationError(
                    f"Seçenek {item['choice'].id}, soru {item['question'].id}'e ait değil."
                )
        return data


class AttemptResultSerializer(serializers.ModelSerializer):
    class Meta:
        model  = QuizAttempt
        fields = ("id", "score", "passed", "attempted_at")
