from django.db import models
from product.models import Product

class Inventory(models.Model):

    product_name = models.OneToOneField(Product , on_delete=models.CASCADE)
    quantity = models.IntegerField()

    def __str__(self):
        return f"{self.product.product_name} - {self.quantity}"