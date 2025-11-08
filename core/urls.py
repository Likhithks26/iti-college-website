from django.urls import path
from . import views

urlpatterns = [
    # --- Main Navigation / Core Pages ---
    
    # 1. Root URL (Home Page)
    path('', views.index, name='home'),
    
    # --- Admission Pages ---
    
    # 2. Application Form (This is typically included via the courses app in project-level urls.py, 
    # but since you defined the view in core/views.py, keeping it here is fine.)
    path('apply/', views.apply_admission, name='apply'),
    
    # 3. Application Success Page
    path('success/', views.success, name='success'),
    
    # 4. How to Apply page
    path('how-to-apply/', views.how_to_apply, name='how_to_apply'),
    
    # 5. Documents Required page
    path('required-documents/', views.required_documents, name='required_documents'),
    
    # --- Other Pages ---
    
    # 6. Staff List
    path('staff/', views.staff_list, name='staff_list'),
    
    # 7. Fee Structure
    path('fees/', views.fee_structure_list, name='fee_structure_list'),

    # 8. NEW PATH ADDED: This provides the name 'trades_list' required by how_to_apply.html
    path('trades/', views.trade_list, name='trades_list'),
]