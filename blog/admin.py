from django.contrib import admin
from blog.models import Blog


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "publication_add", "quantity_views", "created_at")
    list_filter = ("publication_add",)
    search_fields = ("name", "overview")