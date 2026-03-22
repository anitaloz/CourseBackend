from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/users/', include('apps.users.urls')),
    path('api/v1/langs/', include('apps.langs.urls')),
    path('api/v1/user_settings/', include('apps.user_settings.urls')),
    path('api/v1/categories/', include('apps.categories.urls')),
    path('api/v1/quiz/', include('apps.quiz.urls')),
    path('api/v1/srs/', include('apps.srs.urls')),
    path('api/v1/mistakes/', include('apps.mistakes_algorithm.urls')),
]
