from django.contrib import admin
from .models import Employee

# Register your models here.
# Nur registrierte Modelle werden im Admin-Panel angezeigt
admin.site.register(Employee)

