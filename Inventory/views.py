from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from .models import Inventory, StockAlert
from product.models import Product

@login_required
def inventory_management(request):

    
    inventory_items= None

    if request.user.is_superuser:
        role="admin"

    else:
        role=request.user.userprofile.role

    if role not in ['admin','manager']:
        return redirect('login')

    message = ""
    error = ""

    if request.method=="POST":
        inventory_id=request.POST.get('inventory_id')
        add_quantity=request.POST.get('add')
        reduce_quantity=request.POST.get('reduce')


        try:
            item=Inventory.objects.get(id=inventory_id)
        except Inventory.DoesNotExist:
            error = "Item not found"
            return render(request,'inventory_management.html',{'error':error})

        add_quantity = int(add_quantity) if add_quantity else 0
        reduce_quantity= int(reduce_quantity) if reduce_quantity else 0

        if add_quantity > 0:
            item.quantity += add_quantity
            message = "Stock added successfully"

        elif reduce_quantity > 0:
            if item.quantity < reduce_quantity:
                error = "Not enough stock"
            else:
                item.quantity -= reduce_quantity
                message = "Stock reduced successfully"

        else:
            error = "Enter quantity"

        item.save()
        return redirect('inventory')
    
    search = request.GET.get('search')
    low_stock = request.GET.get('low_stock')
    out_of_stock = request.GET.get('out_of_stock')

    queryset = Inventory.objects.select_related('product_name')

    if search:
        queryset = queryset.filter(
            product_name__product_name__icontains=search
        ) | queryset.filter(
            product_name__sku__icontains=search
        )

    if low_stock:
        queryset = queryset.filter(quantity__lt=50)

    if out_of_stock:
        queryset = queryset.filter(quantity=0)

    if search or low_stock or out_of_stock:
        inventory_items = queryset

    return render(request, 'inventory_management.html', {
        'inventory_items': inventory_items,
        'message': message,
        'error': error
    })

    Inventory.objects.select_related('product_name')

    if request.method == "POST":

        if 'notify' in request.POST:
            product_id = request.POST.get('product_id')

            try:
                product = Product.objects.get(id=product_id)

                StockAlert.objects.create(
                    product=product,
                    message="Stock is low or out of stock",
                    created_by=request.user
                )

            except Product.DoesNotExist:
                pass

            return redirect('inventory_management')

    return render(request, 'inventory_management.html', {
        'inventory_items': inventory_items
    })

def send_alert(request):

    if request.method == "POST":
        product_id = request.POST.get('product_id')

        try:
            product = Product.objects.get(id=product_id)

            if not StockAlert.objects.filter(product=product, status='pending').exists():
                StockAlert.objects.create(
                    product=product,
                    message="Stock is low or out of stock",
                    created_by=request.user
                )

        except Product.DoesNotExist:
            pass

    return redirect('staff_dashboard')