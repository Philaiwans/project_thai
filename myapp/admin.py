from django.contrib import admin
from django.utils.html import format_html
from .models import JobPost, Fortune

@admin.register(JobPost)
class JobPostAdmin(admin.ModelAdmin):
    list_display = (
        "company_name",
        "province",
        "position",
        "salary",
        "type_of_work",
        "created_at",
        "preview_image",
    )
    search_fields = ("company_name", "province", "position")
    list_filter = ("province", "position", "type_of_work", "created_at")
    ordering = ("-created_at",)

    fieldsets = (
        ("ข้อมูลบริษัท", {
            "fields": ("company_name", "province", "location", "contact")
        }),
        ("ตำแหน่งฝึกงาน", {
            "fields": ("position", "work_time", "duration", "salary", "skills", "grade", "type_of_work")
        }),
        ("วิธีสมัคร", {
            "fields": ("method",)
        }),
        ("เพิ่มเติม", {
            "fields": ("description", "image")
        }),
    )

    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:60px; height:40px; object-fit:cover;" />', obj.image.url)
        return "-"
    preview_image.short_description = "รูปภาพ"


@admin.register(Fortune)
class FortuneAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "created_at")
    search_fields = ("title", "description")
    list_filter = ("created_at",)
    ordering = ("-created_at",)
