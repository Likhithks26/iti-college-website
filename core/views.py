from django.shortcuts import render, redirect

# CORRECT IMPORTS: Split based on which app the model belongs to
# Import models related to courses/fees/documents
from courses.models import Trade, Applicant, FeeStructure, RequiredDocument 
# Import models related to core site content (Staff, Homepage Stats)
from core.models import HomepageStat, Staff 

# You will need to make sure the form is available, assuming it is defined in courses/forms.py
from courses.forms import ApplicantForm


# In core/views.py

# ... (other imports and views) ...

# NEW VIEW: To list all trades for the "Review Available Trades" link
def trade_list(request):
    """View to display details about all available trades."""
    trades = Trade.objects.all()
    # You might want a dedicated template like 'core/trade_list.html'
    return render(request, 'core/trade_list.html', {'trades': trades})

# ... (rest of your views) ...

# ====================================================================
# CORE VIEWS (Index and Application Process)
# ====================================================================

# View for the Home Page
def index(request):
    # Fetch the trades
    trades = Trade.objects.all()
    # Fetch the statistics, ordered correctly (implicitly by 'order' in the model)
    stats = HomepageStat.objects.all()

    context = {
        'trades': trades,
        'stats': stats,  # Add the stats to the context for the template
    }
    return render(request, 'core/index.html', context)

# View for the Application Form
def apply_admission(request):
    if request.method == 'POST':
        # If the form is submitted, process the data
        form = ApplicantForm(request.POST)
        if form.is_valid():
            applicant = form.save(commit=False)
            # You can add custom logic here if needed, then save.
            applicant.save() 
            
            # Redirect to the success page after submission
            return redirect('success') 
    else:
        # If it's a GET request, show a blank form
        form = ApplicantForm()

    trades = Trade.objects.all() # Fetch trades for trade preference selection
    context = {'form': form, 'trades': trades}
    return render(request, 'core/apply.html', context)

# Simple success page view
def success(request):
    return render(request, 'core/success.html')


# ====================================================================
# QUICK LINKS VIEWS (Staff, Fees, Admission Info)
# ====================================================================

# NEW VIEW 1: For the 'Staff & Instructors' Quick Link
def staff_list(request):
    # This fetches the data from the Staff model, ordered by the 'order' field
    staffs = Staff.objects.all()
    return render(request, 'core/staff_list.html', {'staffs': staffs})

# NEW VIEW 2: For the 'Fee Structure' Quick Link
def fee_structure_list(request):
    # This fetches and orders the fee data by trade name and descending year
    fees = FeeStructure.objects.all().order_by('trade__name', '-year')
    return render(request, 'core/fee_structure_list.html', {'fees': fees})
    
# NEW VIEW 3: For the 'Documents Required' Admission Link
def required_documents(request):
    # This fetches and orders the document data
    documents = RequiredDocument.objects.all().order_by('-is_mandatory', 'name')
    return render(request, 'core/documents.html', {'documents': documents})
    
# NEW VIEW 4: For the 'How to Apply' Admission Link
def how_to_apply(request):
    # This renders a simple template with application guidelines
    # You could fetch an AdmissionDocument model instance here if you wanted admin control
    return render(request, 'core/how_to_apply.html', {})