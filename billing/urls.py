from django.urls import path
from .views import billing , checkout , invoice_view , billing_history , edit_invoice , bill_history

urlpatterns = [
    path('', billing, name='billing'),
    path('checkout/', checkout , name='checkout'),
    path('invoice/<int:invoice_id>/', invoice_view, name='invoice'),
    path('history/', billing_history, name='billing_history'),
    path('edit-invoice/<int:id>/', edit_invoice, name='edit_invoice'),
    path('bill_history/', bill_history, name='bill_history'),
]
