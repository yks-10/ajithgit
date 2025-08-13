from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone_number', 'city', 'gender', 'is_active', 'enrollment_date')
    list_filter = ('gender', 'is_active', 'city', 'state', 'enrollment_date')
    search_fields = ('first_name', 'last_name', 'email', 'phone_number', 'city')
    readonly_fields = ('enrollment_date', 'created_at', 'updated_at')
    ordering = ('-created_at',)
    
    fieldsets = (
        (_('Personal Information'), {
            'fields': ('first_name', 'last_name', 'email', 'phone_number', 'date_of_birth', 'gender')
        }),
        (_('Address Information'), {
            'fields': ('address', 'city', 'state', 'country')
        }),
        (_('Status Information'), {
            'fields': ('is_active', 'enrollment_date', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related()
