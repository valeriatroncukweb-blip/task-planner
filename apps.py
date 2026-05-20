from django.contrib import admin

from .models import Profile, Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'date', 'is_completed', 'owner')
    list_filter = ('is_completed', 'date')
    search_fields = ('text',)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'email_verified')
