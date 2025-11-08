# iti_portal/core/views.py (MODIFIED)

from django.shortcuts import render, redirect # <-- Add redirect
from courses.models import Trade, Applicant
from courses.forms import ApplicantForm # <-- Import the new form

# View for the Home Page
def index(request):
    trades = Trade.objects.all()
    context = {'trades': trades}
    return render(request, 'core/index.html', context)

# View for the Application Form
def apply_admission(request):
    if request.method == 'POST':
        # If the form is submitted, process the data
        form = ApplicantForm(request.POST)
        if form.is_valid():
            # Save the Applicant details to the database (Applicant model)
            applicant = form.save(commit=False)
            # The custom fields (father_name, village, etc.) are NOT saved 
            # to Applicant model but used for validation/temporary logging if needed.
            # Since the requirement is to show the core details in the Admin, 
            # the ModelForm handles the Applicant fields (name, email, trade, percent).
            applicant.save() 
            
            # Redirect to a success page or back to the home page with a message
            return redirect('success') # Use a simple success view for now
    else:
        # If it's a new request, show a blank form
        form = ApplicantForm()

    trades = Trade.objects.all() # Fetch trades to display selection
    context = {'form': form, 'trades': trades}
    return render(request, 'core/apply.html', context)

# Simple success page view
def success(request):
    return render(request, 'core/success.html')