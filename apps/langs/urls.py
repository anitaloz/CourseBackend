from django.urls import path
from .views import LangListCreateView, LangDetailView

urlpatterns = [
    path('', LangListCreateView.as_view(), name='langs'),
    path('<int:pk>/', LangDetailView.as_view(), name='lang_detail'),
]
