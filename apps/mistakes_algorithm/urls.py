from django.urls import path
from .views import CodeUploadView

urlpatterns = [
    path('upload/path/', CodeUploadView.as_view(), name='upload'),
]