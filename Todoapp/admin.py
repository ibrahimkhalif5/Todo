from django.contrib import admin
from .models import Task
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'completed', 'created_at', 'updated_at')
    search_fields = ('title',)


# Register your models here.
admin.site.register(Task)

