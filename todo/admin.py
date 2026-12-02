from django.contrib import admin
from .models import Task

class TaskAdmin(admin.ModelAdmin):
   list_display = ('task', 'is_complete', 'updated_at')
   search_fields = ('task',)

admin.site.register(Task, TaskAdmin)


# Register your models here.
