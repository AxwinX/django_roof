import re

from django import forms
from django.utils import timezone

from .models import Appointment, Product, Enquiry, Service, Profile


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment
        fields = [
            'first_name',
            'last_name',
            'city',
            'phone',
            'email',
            'date',
            'time',
            'service',
            'message',
        ]

    def clean_date(self):
        date = self.cleaned_data['date']
        if date < timezone.localdate():
            raise forms.ValidationError("Please choose today or a future date.")
        return date

    def clean_phone(self):
        phone = re.sub(r'[\s\-]', '', self.cleaned_data['phone'])
        if not re.fullmatch(r'\d{10}', phone):
            raise forms.ValidationError("Enter a valid 10-digit phone number.")
        return phone


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "description", "image", "product_type", "is_active"]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'image': forms.URLInput(attrs={'placeholder': 'https://example.com/image.jpg'}),
        }


class EnquiryForm(forms.ModelForm):
    """Public enquiry form (shown on the home page)."""

    class Meta:
        model = Enquiry
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_phone(self):
        phone = re.sub(r'[\s\-]', '', self.cleaned_data.get('phone', ''))
        if phone and not re.fullmatch(r'\d{10}', phone):
            raise forms.ValidationError("Enter a valid 10-digit phone number.")
        return phone


class EnquiryStaffForm(forms.ModelForm):
    """Staff-only form: same as EnquiryForm plus the status field."""

    class Meta:
        model = Enquiry
        fields = ['name', 'email', 'phone', 'subject', 'message', 'status']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name', 'service_type', 'description', 'image', 'is_active', 'price']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'image': forms.URLInput(attrs={'placeholder': 'https://example.com/image.jpg'}),
        }


class ProfileImageForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["image"]
        widgets = {
            "image": forms.ClearableFileInput(
                attrs={"accept": "image/jpeg,image/png,image/webp", "id": "id_image"}
            )
        }

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if not image:
            raise forms.ValidationError("Please choose an image to upload.")
        return image
