from django.contrib import admin
from .models import Staff, HomepageStat

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    # Display these columns on the list page
    list_display = ('name', 'designation', 'qualification', 'order', 'photo')
    # Allow changing the display order directly from the list
    list_editable = ('order',)
    list_filter = ('designation',)
    search_fields = ('name', 'designation', 'qualification')

@admin.register(HomepageStat)
class HomepageStatAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'order')
    list_editable = ('order',)
    ordering = ('order',)
    search_fields = ('title', 'description')