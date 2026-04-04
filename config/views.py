from django.shortcuts import render,redirect


#defining a function for home page
def home(request):
    return render(request,'home.html')

def login(request):
    return render(request,'login.html')