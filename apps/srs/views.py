from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from .models import SRSTools
from .serializers import SRSToolsSerializer

class SRSListCreateView(generics.ListCreateAPIView):
    serializer_class = SRSToolsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SRSTools.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class SRSDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SRSToolsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return SRSTools.objects.filter(user=self.request.user)


class SRSUpdateView(generics.UpdateAPIView):
    serializer_class = SRSToolsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return SRSTools.objects.filter(user=self.request.user)
