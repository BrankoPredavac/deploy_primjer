from django.contrib import admin
from django.utils.html import format_html

from .models import Feedback, FeedbackAttachment


class FeedbackAttachmentInline(admin.TabularInline):
    model = FeedbackAttachment
    extra = 1
    fields = ("file", "uploaded_at", "file_link")
    readonly_fields = ("uploaded_at", "file_link")
    show_change_link = True

    @admin.display(description="File preview")
    def file_link(self, obj):
        if obj.pk and obj.file:
            return format_html(
                '<a href="{}" target="_blank">Open file</a>', obj.file.url
            )
        return "-"


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "rating",
        "slug",
        "email",
        "phone",
        "attachments_count",
        "comment_short",
        "created_at",
    )
    list_filter = ("rating", "created_at", "slug")
    search_fields = ("name", "email", "phone", "comment", "loved_most")
    readonly_fields = ("created_at", "attachments_count")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)
    list_per_page = 25
    inlines = [FeedbackAttachmentInline]

    fieldsets = (
        ("Basic info", {"fields": ("name", "rating", "slug", "created_at")}),
        ("Contact", {"fields": ("email", "phone")}),
        ("Feedback content", {"fields": ("comment", "loved_most")}),
        ("Meta", {"fields": ("attachments_count",)}),
    )

    actions = ("clear_rating", "set_rating_5", "set_rating_4", "set_rating_3")

    def get_readonly_fields(self, request, obj=None):
        # Dodaj slug u readonly_fields kada objekt već postoji
        if obj:
            return super().get_readonly_fields(request, obj) + ("slug",)
        return super().get_readonly_fields(request, obj)

    @admin.display(description="Attachments")
    def attachments_count(self, obj):
        return obj.attachments.count()

    @admin.display(description="Comment")
    def comment_short(self, obj):
        if not obj.comment:
            return "-"
        return obj.comment[:60] + ("..." if len(obj.comment) > 60 else "")

    @admin.action(description="Clear selected ratings")
    def clear_rating(self, request, queryset):
        updated = queryset.update(rating=None)
        self.message_user(request, f"{updated} feedback item(s) had rating cleared.")

    @admin.action(description="Set selected ratings to 5.0")
    def set_rating_5(self, request, queryset):
        updated = queryset.update(rating=5.0)
        self.message_user(request, f"{updated} feedback item(s) set to 5.0.")

    @admin.action(description="Set selected ratings to 4.0")
    def set_rating_4(self, request, queryset):
        updated = queryset.update(rating=4.0)
        self.message_user(request, f"{updated} feedback item(s) set to 4.0.")

    @admin.action(description="Set selected ratings to 3.0")
    def set_rating_3(self, request, queryset):
        updated = queryset.update(rating=3.0)
        self.message_user(request, f"{updated} feedback item(s) set to 3.0.")


@admin.register(FeedbackAttachment)
class FeedbackAttachmentAdmin(admin.ModelAdmin):
    list_display = ("id", "feedback", "file_name", "file_link", "uploaded_at")
    list_filter = ("uploaded_at",)
    search_fields = ("feedback__name", "feedback__email", "file")
    readonly_fields = ("uploaded_at", "file_link")
    date_hierarchy = "uploaded_at"
    ordering = ("-uploaded_at",)

    @admin.display(description="File name")
    def file_name(self, obj):
        if obj.file:
            return obj.file.name.split("/")[-1]
        return "-"

    @admin.display(description="File")
    def file_link(self, obj):
        if obj.file:
            return format_html(
                '<a href="{}" target="_blank">Open file</a>', obj.file.url
            )
        return "-"
