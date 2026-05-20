from django.urls import path
from .views import QuizDetailView, SubmitQuizView, MyAttemptsView

urlpatterns = [
    path("<int:quiz_id>/",        QuizDetailView.as_view(),  name="quiz-detail"),
    path("<int:quiz_id>/submit/", SubmitQuizView.as_view(),  name="quiz-submit"),
    path("my-attempts/",          MyAttemptsView.as_view(),  name="my-attempts"),
]
