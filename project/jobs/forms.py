from django import forms
from .models import JobApplication

class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['applicant_name', 'applicant_email', 'phone', 'resume', 'skills', 'cover_letter']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        if user:
            self.fields['applicant_name'].initial = user.username
            self.fields['applicant_email'].initial = user.email
            
            self.fields['phone'].initial = user.phone
            
            self.fields['resume'].initial = user.resume
            
            self.fields['skills'].initial = user.skills
