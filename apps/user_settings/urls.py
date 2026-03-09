from django.urls import path

from .views import UserSettingsListView, UpdateSettingsView

urlpatterns = [
    path('', UserSettingsListView.as_view(), name='user_settings'),
    path('update/', UpdateSettingsView.as_view(), name='user_settings'),
]
