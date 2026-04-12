from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    name=models.OneToOneField(User, on_delete=models.CASCADE)
    role=models.CharField(max_length=20)
    phone=models.CharField(max_length=15, null=True , blank=True)
    photo=models.ImageField(upload_to='users/',null=True,blank=True)
    manager=models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True,related_name='manage_staff')

    def __str__(self):
        return f"{self.name.username} - {self.role}"

