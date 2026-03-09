from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from .models import UserSettings
from .serializers import UserSettingsSerializer

class UserSettingsDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSettingsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return UserSettings.objects.get(user=self.request.user)

    def perform_update(self, serializer):
        serializer.save(user=self.request.user)

class UserSettingsFullView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        settings = UserSettings.objects.get(user=request.user)
        lang = settings.lang
        return Response({
            "settings_id": settings.id,
            "lang_id": lang.id,
            "lang_name": lang.name,
            "lang_lvl": settings.lang_lvl
        })


class UserSettingsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        settings = UserSettings.objects.filter(user=request.user)
        serializer = UserSettingsSerializer(settings, many=True)
        return Response(serializer.data)

class UpdateSettingsView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request):
        lang_id = request.data["lang_id"]
        level = request.data["level"]

        settings = UserSettings.objects.get(user=request.user, lang_id=lang_id)
        settings.level = level
        settings.save()

        return Response(UserSettingsSerializer(settings).data)

class UserSettingsByLangView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        lang_id = request.query_params.get("lang_id")
        settings = UserSettings.objects.get(user=request.user, lang_id=lang_id)
        serializer = UserSettingsSerializer(settings)
        return Response(serializer.data)

class UserSettingsListView(generics.ListAPIView):
    serializer_class = UserSettingsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return UserSettings.objects.filter(user=user)