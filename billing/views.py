from django.shortcuts import render, redirect
from product.models import Product
from .models import Invoice, InvoiceItem
from django.utils.dateparse import parse_date
from django.db.models import Q


def billing(request):

    cart = request.session.get('cart', {})

    if request.method == "POST":

        if 'remove' in request.POST:
            product_id = request.POST.get('product_id')
            cart.pop(product_id, None)
            request.session['cart'] = cart
            return redirect('billing')

        if 'update_qty' in request.POST:
            product_id = request.POST.get('product_id')
            qty = int(request.POST.get('quantity'))

            if product_id in cart:
                if qty > 0:
                    cart[product_id]['quantity'] = qty
                    cart[product_id]['total'] = cart[product_id]['price'] * qty
                else:
                    cart.pop(product_id)

            request.session['cart'] = cart
            return redirect('billing')

        search = request.POST.get('search')
        qty = int(request.POST.get('quantity'))

        try:
            product = Product.objects.get(sku=search)
        except Product.DoesNotExist:
            try:
                product = Product.objects.get(product_name__icontains=search)
            except Product.DoesNotExist:
                return render(request, 'billing.html', {
                    'cart': cart,
                    'error': "Product not found"
                })

        product_id = str(product.id)

        if product_id in cart:
            cart[product_id]['quantity'] += qty
        else:
            cart[product_id] = {
                'name': product.product_name,
                'sku': product.sku,
                'price': float(product.price),
                'quantity': qty,
                'total': float(product.price) * qty
            }

        cart[product_id]['total'] = cart[product_id]['price'] * cart[product_id]['quantity']

        request.session['cart'] = cart
        return redirect('billing')

    grand_total = sum(item['total'] for item in cart.values())

    return render(request, 'billing.html', {
        'cart': cart,
        'grand_total': grand_total
    })


def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('billing')

    total_amount = sum(item['total'] for item in cart.values())

    invoice = Invoice.objects.create(
        user=request.user,
        total_amount=total_amount
    )

    for item in cart.values():
        InvoiceItem.objects.create(
            invoice=invoice,
            product_name=item['name'],
            sku=item.get('sku', ''),
            quantity=item['quantity'],
            price=item['price'],
            total=item['total']
        )

    request.session['cart'] = {}

    return redirect('invoice', invoice_id=invoice.id)

def invoice_view(request, invoice_id):
    invoice = Invoice.objects.get(id=invoice_id)
    items = InvoiceItem.objects.filter(invoice=invoice)

    return render(request, 'invoice.html', {
        'invoice': invoice,
        'items': items
    })

def billing_history(request):

    invoices = Invoice.objects.filter(user=request.user).order_by('-created_at')

    date = request.GET.get('date')

    if date:
        parsed_date = parse_date(date)
        if parsed_date:
            invoices = invoices.filter(created_at__date=parsed_date)

    return render(request, 'billing_history.html', {
        'invoices': invoices
    })

def edit_invoice(request, id):
    invoice = Invoice.objects.get(id=id)
    items = invoice.invoiceitem_set.all()

    cart = {}

    for item in items:
        cart[str(item.id)] = {
            'name': item.product_name,   
            'price': item.price,
            'quantity': item.quantity,
            'total': item.total
        }

    request.session['cart'] = cart

    return redirect('billing')

def bill_history(request):
    invoices = Invoice.objects.all()

    action = request.GET.get('action')
    search = request.GET.get('search')
    date = request.GET.get('date')

    if action == "search" and search:
        invoices = invoices.filter(
            Q(id__icontains=search) |
            Q(user__username__icontains=search)
        )

    elif action == "filter" and date:
        invoices = invoices.filter(created_at__date=date)

    return render(request, 'bill_history.html', {
        'invoices': invoices
    })