from django.db import models


class Trade(models.Model):
    name = models.CharField(max_length=100)
    duration_years = models.IntegerField(default=1)
    
    # NEW FIELD ADDED: FileField for Syllabus PDF
    syllabus_pdf = models.FileField(
        upload_to='trade_syllabi/',  # Files will be stored in media/trade_syllabi/
        null=True, 
        blank=True, 
        verbose_name="Syllabus PDF"
    )

    class Meta:
        verbose_name_plural = "Trades"
        ordering = ['name']

    def __str__(self):
        return self.name

# ----------------------------------------------------------------------

class Applicant(models.Model):
    # Choices for Gender field
    GENDER_CHOICES = [
        ('M', 'Male'), 
        ('F', 'Female'), 
        ('O', 'Other')
    ]
    
    # Personal Details
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    
    # Application Details
    trade_preference_1 = models.ForeignKey(
        Trade, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='applicants_p1',
        verbose_name="First Trade Preference"
    )
    trade_preference_2 = models.ForeignKey(
        Trade, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, # Added blank=True since a 2nd preference may be optional
        related_name='applicants_p2',
        verbose_name="Second Trade Preference"
    )
    is_admitted = models.BooleanField(default=False)
    application_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Applicants"
        ordering = ['-application_date']

    def __str__(self):
        return f"{self.first_name} {self.last_name} (Pref: {self.trade_preference_1 or 'N/A'})"

# ----------------------------------------------------------------------

class FeeStructure(models.Model):
    """Stores the specific fee breakdown for a trade and year."""
    trade = models.ForeignKey(Trade, on_delete=models.CASCADE, help_text="Select the Trade this fee applies to")
    year = models.IntegerField(help_text="Year of the fee structure (e.g., 2024)")
    tution_fee = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Tuition Fee")
    exam_fee = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Examination Fee")
    other_fees = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Other Fees/Materials")

    class Meta:
        verbose_name = "Trade Fee Structure"
        verbose_name_plural = "Trade Fee Structures"
        # Constraint to ensure only one fee structure per trade per year
        unique_together = ('trade', 'year') 
        ordering = ['trade__name', '-year']

    def __str__(self):
        return f"Fee Structure for {self.trade.name} ({self.year})"

# ----------------------------------------------------------------------

class RequiredDocument(models.Model):
    """Checklist items for admission application."""
    name = models.CharField(max_length=150, unique=True, help_text="e.g., 10th Class Mark Sheet")
    is_mandatory = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = "Required Documents"
        ordering = ['-is_mandatory', 'name']

    def __str__(self):
        return self.name