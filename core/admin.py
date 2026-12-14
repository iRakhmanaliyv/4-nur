from django.contrib import admin

from .models import Prayer, Recitation, Story


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "created_at")
    list_filter = ("is_published",)
    search_fields = ("title", "body")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Prayer)
class PrayerAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "rakats", "order", "is_published")
    list_filter = ("category", "is_published")
    search_fields = ("name", "summary", "body")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Recitation)
class RecitationAdmin(admin.ModelAdmin):
    list_display = ("name", "context", "order", "is_published")
    list_filter = ("is_published",)
    search_fields = ("name", "translit", "meaning")
    prepopulated_fields = {"slug": ("name",)}
