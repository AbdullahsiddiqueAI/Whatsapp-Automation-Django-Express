from django.contrib import admin
from .models import RishtaProfile


@admin.register(RishtaProfile)
class RishtaProfileAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "gender",
        "age",
        "location",
        "processed",
        "has_contact_info",
        "created_at",
    )
    list_filter = ("gender", "marital_status", "location", "processed", "created_at")
    search_fields = ("name", "full_text", "education", "job", "location", "phone")
    readonly_fields = ("created_at",)
    list_per_page = 25
    list_editable = ("processed",)
    date_hierarchy = "created_at"

    fieldsets = (
        (
            "Basic Information",
            {"fields": ("name", "gender", "age", "marital_status", "height")},
        ),
        ("Location & Background", {"fields": ("location", "caste", "sect")}),
        ("Education & Career", {"fields": ("education", "job")}),
        (
            "Contact & Additional Info",
            {"fields": ("phone", "family_info", "requirements")},
        ),
        ("Status", {"fields": ("processed",)}),
        (
            "Original Data",
            {"fields": ("full_text", "created_at"), "classes": ("collapse",)},
        ),
    )

    def has_contact_info(self, obj):
        """Check if profile has contact information"""
        return obj.has_contact_info

    has_contact_info.boolean = True
    has_contact_info.short_description = "Has Contact Info"

    def get_queryset(self, request):
        """Optimize queryset for admin list view"""
        return super().get_queryset(request).select_related()

    def save_model(self, request, obj, form, change):
        """Custom save logic if needed"""
        super().save_model(request, obj, form, change)

    actions = ["mark_as_processed", "mark_as_unprocessed", "export_to_csv"]

    def mark_as_processed(self, request, queryset):
        """Mark selected profiles as processed"""
        updated = queryset.update(processed=True)
        self.message_user(request, f"{updated} profiles marked as processed.")

    mark_as_processed.short_description = "Mark selected profiles as processed"

    def mark_as_unprocessed(self, request, queryset):
        """Mark selected profiles as unprocessed"""
        updated = queryset.update(processed=False)
        self.message_user(request, f"{updated} profiles marked as unprocessed.")

    mark_as_unprocessed.short_description = "Mark selected profiles as unprocessed"

    def export_to_csv(self, request, queryset):
        """Export selected profiles to CSV"""
        import csv
        from django.http import HttpResponse
        from django.utils import timezone

        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = (
            f'attachment; filename="rishta_profiles_{timezone.now().strftime("%Y%m%d_%H%M%S")}.csv"'
        )

        writer = csv.writer(response)
        writer.writerow(
            [
                "Name",
                "Gender",
                "Age",
                "Marital Status",
                "Height",
                "Caste",
                "Education",
                "Job",
                "Location",
                "Sect",
                "Phone",
                "Family Info",
                "Requirements",
                "Processed",
                "Created At",
            ]
        )

        for profile in queryset:
            writer.writerow(
                [
                    profile.name,
                    profile.gender,
                    profile.age,
                    profile.marital_status,
                    profile.height,
                    profile.caste,
                    profile.education,
                    profile.job,
                    profile.location,
                    profile.sect,
                    profile.phone,
                    profile.family_info,
                    profile.requirements,
                    profile.processed,
                    profile.created_at,
                ]
            )

        return response

    export_to_csv.short_description = "Export selected profiles to CSV"
