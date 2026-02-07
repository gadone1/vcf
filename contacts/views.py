from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Contact
from .forms import ContactForm

def contact_list(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            cleaned_phone = form.cleaned_data.get("phone")
            if Contact.objects.filter(phone=cleaned_phone).exists():
                form.add_error("phone", "This phone number already exists.")
            else:
                form.save()
                messages.success(request, "Your contact has been verified successfully!")
                return redirect("contact_list")
        messages.error(request, "Please fix the errors below and resubmit.")
    else:
        form = ContactForm()

    contacts = Contact.objects.all() if request.user.is_authenticated and request.user.is_staff else None
    contacts_count = Contact.objects.count()
    return render(
        request,
        "contacts/contact_list.html",
        {"form": form, "contacts": contacts, "contacts_count": contacts_count},
    )

def export_vcf(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return HttpResponse("Unauthorized", status=401)

    contacts = Contact.objects.all()
    vcf_content = ""
    for contact in contacts:
        vcf_content += "BEGIN:VCARD\nVERSION:3.0\n"
        vcf_content += f"FN:{contact.name}\n"
        vcf_content += f"TEL:{contact.phone}\n"
        if contact.email:
            vcf_content += f"EMAIL:{contact.email}\n"
        vcf_content += "END:VCARD\n"

    response = HttpResponse(vcf_content, content_type="text/vcard")
    response["Content-Disposition"] = 'attachment; filename="contacts.vcf"'
    return response
