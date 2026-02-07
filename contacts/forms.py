from django import forms
from .models import Contact
import phonenumbers


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "phone"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
            }),
            "phone": forms.TextInput(attrs={
                "class": "mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

        if not phone:
            return phone

        # Try parsing with auto-detection if starts with +, otherwise default Rwanda.
        try:
            default_region = None if phone.strip().startswith("+") else "RW"
            parsed_number = phonenumbers.parse(phone, default_region)
        except phonenumbers.NumberParseException:
            raise forms.ValidationError("Invalid phone number format.")

        # Check if it's a valid phone number
        if not phonenumbers.is_valid_number(parsed_number):
            raise forms.ValidationError("This phone number is not valid.")

        # Normalize to E.164 and prevent duplicates
        formatted_phone = phonenumbers.format_number(
            parsed_number,
            phonenumbers.PhoneNumberFormat.E164,
        )
        if Contact.objects.filter(phone=formatted_phone).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("This phone number already exists.")

        return formatted_phone
