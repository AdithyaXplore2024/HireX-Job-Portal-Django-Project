from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, ContactMessage
from jobs.models import Job

class JobSeekerForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'full_name', 'profile_pic', 'phone', 'resume', 'skills', 'bio', 'location', 'introduction']


class EditProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ["username", "email", "phone", "profile_pic", "resume", "bio", "skills"]
        widgets = {
            "bio": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "skills": forms.TextInput(attrs={"class": "form-control", "placeholder": "Python, Django, AI, etc."}),
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['full_name', 'email', 'subject', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your Message', 'rows': 5}),
        }