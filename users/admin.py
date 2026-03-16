from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'country', 'city', 'created_at']
    search_fields = ['user__username', 'country', 'city']
    list_filter = ['created_at', 'country']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Usuario', {
            'fields': ('user',)
        }),
        ('Información de Perfil', {
            'fields': ('phone', 'country', 'city')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
