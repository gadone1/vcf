from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Contact
from .forms import ContactForm

def contact_list(request):
    contacts = Contact.objects.all()
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("contact_list")
    else:
        form = ContactForm()
    return render(request, "contacts/contact_list.html", {"form": form, "contacts": contacts})

def export_vcf(request):
    contacts = Contact.objects.all()
    vcf_data = ""
    for c in contacts:
        vcf_data += f"""BEGIN:VCARD
VERSION:3.0
FN:{c.name}
TEL:{c.phone}
EMAIL:{c.email or ''}
END:VCARD
"""
    response = HttpResponse(vcf_data, content_type="text/vcard")
    response["Content-Disposition"] = 'attachment; filename="contacts.vcf"'
    return response
