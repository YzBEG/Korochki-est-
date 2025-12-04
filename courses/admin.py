from django.contrib import admin
from .models import Course, LearningRequest

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'duration')
    search_fields = ('name', 'description')

@admin.register(LearningRequest)
class LearningRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'course', 'status', 'desired_start_date', 'created_at')
    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'course__name')
    list_editable = ('status',)
    readonly_fields = ('created_at', 'updated_at')
