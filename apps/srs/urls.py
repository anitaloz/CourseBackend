from django.urls import path
from .views import SRSListCreateView, SRSDetailView

urlpatterns = [
    path('', SRSListCreateView.as_view(), name='srs'),
    path('<int:pk>/', SRSDetailView.as_view(), name='srs_detail'),
]
