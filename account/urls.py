from django.urls import path
from .views import login_page, admin_dashboard , logout_page ,manager_dashboard,staff_dashboard,add_user,delete_user ,manager_staff ,assign_manager,notify_stock

urlpatterns = [
    path('', login_page , name='login'),
    path('admin_dashboard/', admin_dashboard , name='admin_dashboard'),
    path('logout/',logout_page,name='logout'),
    path('manager_dashboard/', manager_dashboard , name='manager_dashboard'),
    path('staff_dashboard/', staff_dashboard , name='staff_dashboard'),
    path('user/',add_user , name='user'),
    path('delete-user/<int:id>/', delete_user, name='delete_user'),
    path('manager-staff/<int:manager_id>/', manager_staff, name='manager_staff'),
    path('assign-manager/<int:id>/', assign_manager, name='assign_manager'),
    path('notify-stock/<int:product_id>/', notify_stock, name='notify_stock'),
]