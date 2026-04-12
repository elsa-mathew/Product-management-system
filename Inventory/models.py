from django.db import models
from product.models import Product
from django.contrib.auth.models import User

class Inventory(models.Model):

    product_name = models.OneToOneField(Product , on_delete=models.CASCADE)
    quantity = models.IntegerField()

    def __str__(self):
        return f"{self.product.product_name} - {self.quantity}"


class StockAlert(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    message = models.CharField(max_length=255)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    type = models.CharField(max_length=10,default='low')
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='pending')

    def __str__(self):
        return f"{self.product.product_name} - {self.type}"