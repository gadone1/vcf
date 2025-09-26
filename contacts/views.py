from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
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
def contact_list(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            # prevent duplicates
            if Contact.objects.filter(phone=contact.phone).exists():
                messages.error(request, "This contact already exists.")
            else:
                contact.save()
                messages.success(request, "Your contact has been verified successfully!")
            return redirect("contact_list")
    else:
        form = ContactForm()
    contacts = Contact.objects.all()
    return render(request, "contacts/contact_list.html", {"form": form, "contacts": contacts})

def download_vcf(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return HttpResponse("Unauthorized", status=401)

    contacts = Contact.objects.all()

    vcf_content = ""
    for contact in contacts:
        vcf_content += f"BEGIN:VCARD\nVERSION:3.0\n"
        vcf_content += f"FN:{contact.name}\n"
        vcf_content += f"TEL:{contact.phone}\n"
        if contact.email:
            vcf_content += f"EMAIL:{contact.email}\n"
        vcf_content += f"END:VCARD\n"

    response = HttpResponse(vcf_content, content_type="text/vcard")
    response["Content-Disposition"] = 'attachment; filename="contacts.vcf"'
    return response
