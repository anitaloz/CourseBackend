from django.urls import path
from .views import QuizQuestionListCreateView, QuizQuestionDetailView, OptionListCreateView, OptionDetailView

urlpatterns = [
    path('', QuizQuestionListCreateView.as_view(), name='quiz'),
    path('<int:pk>/', QuizQuestionDetailView.as_view(), name='quiz_detail'),
    path('options/', OptionListCreateView.as_view(), name='quiz'),
    path('options/<int:pk>/', OptionDetailView.as_view(), name='option_detail'),
]
