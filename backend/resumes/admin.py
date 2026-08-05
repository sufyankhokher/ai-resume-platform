from django.contrib import admin

from .models import Resume


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "candidate",
        "title",
        "file_size",
        "is_default",
        "is_parsed",
        "uploaded_at",
    )
    list_filter = (
        "is_default",
        "is_parsed",
        "uploaded_at",
    )
    search_fields = (
        "title",
        "candidate__email",
        "candidate__username",
    )
    readonly_fields = (
        "file_size",
        "is_default",
        "is_parsed",
        "uploaded_at",
        "updated_at",
    )
    ordering = ("-uploaded_at",)
    list_select_related = ("candidate",)
