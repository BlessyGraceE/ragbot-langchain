from django.contrib import admin
from .models import ClientProfile, DietaryGuidelines, DietaryRecommendation


@admin.register(ClientProfile)
class ClientProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'created_at')
    search_fields = ('name', 'health_conditions')
    list_filter = ('created_at',)


@admin.register(DietaryGuidelines)
class DietaryGuidelinesAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at')
    search_fields = ('title', 'content')
    list_filter = ('category', 'created_at')


@admin.register(DietaryRecommendation)
class DietaryRecommendationAdmin(admin.ModelAdmin):
    list_display = ('client', 'created_at')
    search_fields = ('client__name', 'recommendations')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)

