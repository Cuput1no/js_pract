from django.contrib import admin

from .models import RegisteredUser, Transport

# Register your models here.
admin.site.register(RegisteredUser)
admin.site.register(Transport)