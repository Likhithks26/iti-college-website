from django.db import models

class Staff(models.Model):
    """Model for Staff and Instructor details."""
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100) # Instructor, Principal, Clerk, etc.
    qualification = models.CharField(max_length=200)
    # Optional field for a staff photo
    photo = models.ImageField(upload_to='staff_photos/', null=True, blank=True)
    # Order field to control display position on the frontend
    order = models.IntegerField(default=10, help_text="Order in which staff appear on the page.")

    class Meta:
        verbose_name = "Staff Member"
        verbose_name_plural = "Staff & Instructors"
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.name} ({self.designation})"

# ----------------------------------------------------------------------

class HomepageStat(models.Model):
    """Model for the small statistics boxes (e.g., 3+, 85%) on the homepage."""
    title = models.CharField(max_length=50, help_text="e.g., 3+, 85%, Govt")
    description = models.CharField(max_length=100, help_text="e.g., Core Trades Offered, Placement & Apprenticeship")
    order = models.IntegerField(default=1, unique=True, help_text="Order in which stats appear on the page (1, 2, 3, 4)")

    class Meta:
        verbose_name = "Homepage Statistic"
        verbose_name_plural = "Homepage Statistics"
        ordering = ['order']

    def __str__(self):
        return f"{self.title} - {self.description}"