from django.db import models

#creating table for category management
class Category(models.Model):
    category_name=models.CharField(max_length=50)    

    def __str__(self):
        return self.category_name

#creating table for product management
class Product(models.Model):
    product_name=models.CharField(max_length=50)
    sku=models.CharField(max_length=20,unique=True) 
    price=models.DecimalField(max_digits=10, decimal_places=2)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)  

    def __str__(self):
        return self.product_name
