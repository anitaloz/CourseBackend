from django.urls import path
from .views import CategoryListCreateView, CategoryDetailView

urlpatterns = [
    path('', CategoryListCreateView.as_view(), name='categories'),
    path('<int:pk>/', CategoryDetailView.as_view(), name='category_detail'),
]
