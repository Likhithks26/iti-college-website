from django.contrib import admin
from .models import Trade, Applicant, FeeStructure, RequiredDocument

@admin.register(Trade)
class TradeAdmin(admin.ModelAdmin):
    list_display = ('name', 'duration_years', 'syllabus_pdf') # ADDED syllabus_pdf
    search_fields = ('name',)

@admin.register(Applicant)
class ApplicantAdmin(admin.ModelAdmin):
    # Display these columns on the list page
    list_display = (
        'first_name', 
        'last_name', 
        'email', 
        'trade_preference_1', 
        'is_admitted', 
        'application_date'
    )
    # Fields to use for filtering the list
    list_filter = ('is_admitted', 'gender', 'trade_preference_1')
    # Fields to use for searching
    search_fields = ('first_name', 'last_name', 'email', 'phone_number')
    # Allow quick editing of the admission status
    list_editable = ('is_admitted',)

@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ('trade', 'year', 'tution_fee', 'exam_fee', 'other_fees')
    list_filter = ('trade', 'year')
    search_fields = ('trade__name',)
    
@admin.register(RequiredDocument)
class RequiredDocumentAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_mandatory')
    list_editable = ('is_mandatory',)
    list_filter = ('is_mandatory',)
    search_fields = ('name',)