from apps.users.models import User
from django.contrib.auth.admin import UserAdmin
from django.contrib import admin

admin.site.register(User, UserAdmin)