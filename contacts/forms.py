from django import forms
from .models import Contact
import phonenumbers

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "phone", "email"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
            }),
            "phone": forms.TextInput(attrs={
                "class": "mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
            }),
            "email": forms.EmailInput(attrs={
                "class": "mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 sm:text-sm"
            }),
        }

    from django import forms
from .models import Contact
import phonenumbers

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "phone", "email"]

    def clean_phone(self):
        phone = self.cleaned_data.get("phone")

        # Try parsing the number with Rwanda as default region
        try:
            parsed_number = phonenumbers.parse(phone, "RW")  # RW = Rwanda
        except phonenumbers.NumberParseException:
            raise forms.ValidationError("Invalid phone number format.")

        # Check if it's a valid phone number
        if not phonenumbers.is_valid_number(parsed_number):
            raise forms.ValidationError("This phone number is not valid.")

        # Return in international format (e.g., +250788123456)
        return phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164)
