from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,logout
from django.contrib.auth import authenticate
from .models import UserProfile

def login_page(request):

    error = None

    if request.method == "POST":
        username=request.POST["username"]
        password=request.POST["password"]
        user=authenticate(request,username=username,password=password)
        
        if user:
            login(request,user)

            if user.is_superuser:
                return redirect('admin_dashboard')
            
            try:
                profile = UserProfile.objects.get(user=user)
            except:
                return render(request,'login.html',{'error' : 'User not found'})

            if profile.role=='manager':
                return redirect('manager_dashboard')

            elif profile.role=='staff':
                return redirect('staff_dashboard')

        else:
            return render(request,'login.html',{'error' : 'User not found'})
    
    return render(request,'login.html')

def admin_dashboard(request):
    return render(request,'admin_dashboard.html')

def manager_dashboard(request):
    return render(request,'manager_dashboard.html')

def staff_dashboard(request):
    return render(request,'staff_dashboard.html')


def add_user(request):

    message = None
    error = None

    if request.method == "POST":
        username=request.POST["username"]
        password=request.POST["password"]
        role=request.POST.get("role")

        if not username or not password or not role:
            error = "All Fields are Required...!"
            return render(request,'user_management.html',{'error':error})

        elif User.objects.filter(username=username).exists():
            error = "User already exists...!"
            return render(request,'user_management.html',{'error':error})

        else:
            user=User.objects.create_user(username=username,password=password)
            UserProfile.objects.create(name=user,role=role)
            message = "Successfully added...!"
            return render(request,'user_management.html',{'message':error})

    return render(request,'user_management.html')

def logout_page(request):
    logout(request)
    return redirect('login') 

