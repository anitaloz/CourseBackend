from rest_framework import generics, permissions
from .models import QuizQuestion, Option
from .serializers import QuizQuestionSerializer, OptionSerializer
from rest_framework.views import APIView
from rest_framework.response import Response

class QuizQuestionListCreateView(generics.ListCreateAPIView):
    queryset = QuizQuestion.objects.all()
    serializer_class = QuizQuestionSerializer
    permission_classes = [permissions.IsAuthenticated]


class QuizQuestionDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = QuizQuestion.objects.all()
    serializer_class = QuizQuestionSerializer
    permission_classes = [permissions.IsAuthenticated]

class OptionListCreateView(generics.ListCreateAPIView):
    queryset = Option.objects.all()
    serializer_class = OptionSerializer
    permission_classes = [permissions.IsAuthenticated]


class OptionDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Option.objects.all()
    serializer_class = OptionSerializer
    permission_classes = [permissions.IsAuthenticated]


# class GenerateTaskView(APIView):
#     def post(self, request):
#         prompt = request.data.get("prompt")
#         result = generate_task(prompt)
#         return Response({"result": result})
