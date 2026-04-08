from django.db import models
from django.contrib.auth.models import User
from product.models import Product

class Bill(models.Model):
    created_by = models.ForeignKey(User , on_delete = models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    total = models.FloatField(default=0)

    def __str__(self):
        return f"Bill {self.id} - {self.total}"

class BillItem(models.Model):
    bill = models.ForeignKey(Bill , on_delete = models.CASCADE , related_name = 'items')
    product = models.ForeignKey(Product , on_delete = models.CASCADE)
    quantity = models.IntegerField()
    price = models.FloatField()

    def __str__(self):
        return f"{self.product.name} - ({self.quantity})"

    def _str_(self):
        return f"Invoice {self.id}"

class Invoice(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    total_amount = models.FloatField()

    def _str_(self):
        return f"Invoice {self.id}"

class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    sku = models.CharField(max_length=50)
    quantity = models.IntegerField()
    price = models.FloatField()
    total = models.FloatField()