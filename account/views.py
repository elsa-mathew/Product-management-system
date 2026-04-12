from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,logout
from django.contrib.auth import authenticate
from .models import UserProfile
from Inventory.models import Inventory,StockAlert
from django.utils.timezone import now
from product.models import Product
from billing.models import Invoice
from django.db.models import Q
from django.db.models import Count


def login_page(request):

    error = ""
    message = ""
    users = None

    if request.method == "POST":
        username=request.POST["username"]
        password=request.POST["password"]
        user=authenticate(request,username=username,password=password)
        
        if user:
            login(request,user)

            if user.is_superuser:
                return redirect('admin_dashboard')
            
            try:
                profile = UserProfile.objects.get(name=user)
            except:
                error = "User not found"
                return render(request,'login.html',{'error' : error})

            if profile.role=='manager':
                return redirect('manager_dashboard')

            elif profile.role=='staff':
                return redirect('staff_dashboard')

        else:
            error = "User not found"
            return render(request,'login.html',{'error' : error})
    
    return render(request,'login.html')

def admin_dashboard(request):
    alerts = StockAlert.objects.filter(status='pending').order_by('-created_at')

    today = now().date()

    total_products = Product.objects.count()
    today_bills = Invoice.objects.filter(created_at__date=today).count()

    return render(request, 'admin_dashboard.html', {
        'alerts': alerts,
        'total_products': total_products,
        'today_bills': today_bills,
    })

def manager_dashboard(request):
    total_products = Product.objects.count()
    low_stock_count = Inventory.objects.filter(quantity__lt=5).count()
    out_of_stock_count = Inventory.objects.filter(quantity=0).count()
    alerts = StockAlert.objects.all().order_by('-created_at')

    low_alerts = alerts.filter(type='low')
    out_alerts = alerts.filter(type='out')
    return render(request, 'manager_dashboard.html', {
        'total_products': total_products,
        'low_stock_count': low_stock_count,
        'out_of_stock_count': out_of_stock_count
    })
def staff_dashboard(request):
    user = request.user
    today = now().date()

    
    today_bills = Invoice.objects.filter(
        created_at__date=today,
        user=user   
    ).count()

   
    total_products = Product.objects.count()

   
    low_stock_items = Inventory.objects.filter(quantity__lt=50, quantity__gt=0)

   
    out_of_stock_items = Inventory.objects.filter(quantity=0)

    return render(request, 'staff_dashboard.html', {
        'user': user,
        'today_bills': today_bills,
        'total_products': total_products,
        'low_stock_items': low_stock_items,
        'out_of_stock_items': out_of_stock_items
    })


def add_user(request):

    message = ""
    error = ""
    users = None
    search_type = None

    managers = User.objects.filter(userprofile__role='manager')

    search = request.GET.get('search')

    if search:
        users = UserProfile.objects.filter(
            Q(name__username__icontains=search) |
            Q(name__email__icontains=search) |
            Q(role__icontains=search)
        )

        if users.filter(role='staff').exists():
            search_type = 'staff'
        elif users.filter(role='manager').exists():
            search_type = 'manager'

        for user in users:
            if user.role == "manager":
                user.staff_count = UserProfile.objects.filter(
                    manager=user.name
                ).count()

    if request.method == "POST":
        username = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        role = request.POST.get("role")
        photo = request.FILES.get("photo")

        manager = None

        if role == "staff":
            manager_id = request.POST.get('manager')
            if manager_id:
                manager = User.objects.get(id=manager_id)

        if not username or not password or not role:
            error = "All required fields must be filled"

        elif User.objects.filter(username=username).exists():
            error = "User already exists"

        else:
            try:
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password
                )

                UserProfile.objects.create(
                    name=user,
                    role=role,
                    phone=phone,
                    photo=photo,
                    manager=manager
                )

                message = "User added successfully"

            except Exception as e:
                error = str(e)

    return render(request, 'user_management.html', {
        'message': message,
        'error': error,
        'users': users,
        'managers': managers,
        'search_type': search_type,
        'search': search
    })

def manager_staff(request, manager_id):

    manager = User.objects.get(id=manager_id)

    staffs = UserProfile.objects.filter(manager_id=manager_id)

    return render(request, 'manager_staff.html', {
        'manager': manager,
        'staffs': staffs
    })

def delete_user(request, id):
    

    if request.method == "POST":

        user_profile = UserProfile.objects.get(id=id)
        user_profile.name.delete()   
        user_profile.delete()       

        message= "User deleted successfully"

    return redirect('user')

def assign_manager(request, id):

    if request.method == "POST":
        manager_id = request.POST.get("manager")

        user_profile = UserProfile.objects.get(id=id)

        if manager_id:
            manager = User.objects.get(id=manager_id)
            user_profile.manager = manager
        else:
            user_profile.manager = None

        user_profile.save()

    return redirect('user')

def logout_page(request):
    logout(request)
    return redirect('login') 

def notify_stock(request, product_id):

    product = Product.objects.get(id=product_id)
    alert_type = request.POST.get('type')

    StockAlert.objects.create(
        product=product,
        created_by=request.user,
        type=alert_type,
        message="Stock issue reported"
    )

    return redirect('staff_dashboard')

