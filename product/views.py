from django.shortcuts import render
from .models import Category, Product
from Inventory.models import Inventory


#function for product_management logic
def product_management(request):


    categories= Category.objects.all()

    if request.method=="POST":

        message = ""
        error = ""  

        #checking that the request is for adding category or product using value
        if request.POST.get('category_name'):                                    
            category_name = request.POST.get('category_name')

            #checking if name field is empty or not
            if not category_name:
                error = "Please enter a category"
            #checking if category already exist in db or not
            elif Category.objects.filter(category_name=category_name).exists():
                error = "Category already exist"
            #creating new category
            else:
                Category.objects.create(category_name=category_name)
                message = "Category successfully added"
                    
            return render(request,'product_management.html',{
                'categories' : categories,
                'error' : error,
                'message' : message
            })
        
        #checking that the request is for adding category or product using value
        if request.POST.get('product_name'):                                    
            product_name = request.POST.get('product_name')
            sku=request.POST.get('sku')
            price=request.POST.get('price')
            category_id=request.POST.get('category')


            #checking if name field is empty or not
            if not product_name or not sku or not price or not category_id:
                error = "All fields required"
                return render(request,'product_management.html',{ 
                    'categories' : categories,
                    'error' : error })

            #checking duplicate already exist in db or not
            if Product.objects.filter(sku=sku).exists():
                error = "Product already exist"
                return render(request,'product_management.html',{ 
                    'categories' : categories,
                    'error' : error })

            try:
                category=Category.objects.get(id=category_id)
            except Category.DoesNotExist:
                error = "Choose a valid category"
                return render(request,'product_management.html',{ 
                    'categories' : categories,
                    'error' : error })
                
            #creating new product
            product=Product.objects.create(
                product_name=product_name,
                sku=sku,
                price=price,
                category=category)

            #creating an inventory for that product
            Inventory.objects.create(
                product_name=product,
                quantity=0)
                    
            message = "Product successfully added"
            return render(request,'product_management.html',{ 
                'categories' : categories,
                'message' : message })

    return render(request,'product_management.html',{
        'categories' : categories,
        })
