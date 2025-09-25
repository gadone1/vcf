from django.contrib import admin
from django.http import HttpResponse
from .models import Contact

def export_as_vcf(modeladmin, request, queryset):
    """Admin action: export selected contacts as a single .vcf file."""
    lines = []
    for c in queryset:
        lines.append("BEGIN:VCARD")
        lines.append("VERSION:3.0")
        lines.append(f"FN:{c.name}")
        # Use TEL only if present
        if c.phone:
            lines.append(f"TEL:{c.phone}")
        if c.email:
            lines.append(f"EMAIL:{c.email}")
        lines.append("END:VCARD")
    vcf_data = "\n".join(lines) + "\n"
    response = HttpResponse(vcf_data, content_type="text/vcard")
    response["Content-Disposition"] = 'attachment; filename="contacts.vcf"'
    return response

export_as_vcf.short_description = "Export selected contacts as .vcf"

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email")
    search_fields = ("name", "phone", "email")
    ordering = ("name",)
    actions = [export_as_vcf]
    list_per_page = 50
