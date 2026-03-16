from django.contrib import admin
from .models import FavoriteCity


@admin.register(FavoriteCity)
class FavoriteCityAdmin(admin.ModelAdmin):
    list_display = ['city_name', 'country', 'user', 'created_at']
    search_fields = ['city_name', 'country', 'user__username']
    list_filter = ['created_at', 'country']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Usuario', {
            'fields': ('user',)
        }),
        ('Ubicación', {
            'fields': ('city_name', 'country', 'latitude', 'longitude')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


