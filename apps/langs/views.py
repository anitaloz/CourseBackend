from rest_framework import generics, permissions
from .models import Lang
from .serializers import LangSerializer

class LangListCreateView(generics.ListCreateAPIView):
    queryset = Lang.objects.all()
    serializer_class = LangSerializer
    permission_classes = [permissions.IsAuthenticated]


class LangDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Lang.objects.all()
    serializer_class = LangSerializer
    permission_classes = [permissions.IsAuthenticated]
