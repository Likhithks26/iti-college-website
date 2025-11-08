from django import forms
from .models import Applicant

class ApplicantForm(forms.ModelForm):
    # Define the fields you want to show in the form
    class Meta:
        model = Applicant
        fields = ['first_name', 'last_name', 'date_of_birth', 'gender', 'email', 'phone_number', 'trade_preference_1', 'trade_preference_2']
        
        # Add widgets for better user experience (e.g., date picker)
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }