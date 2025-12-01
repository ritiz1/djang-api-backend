from django.db import models
from django.contrib.auth.models import User
#model is used for telling django that this is a database table
class Items(models.Model): 
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name =models.CharField( max_length=50)
    category= models.CharField(max_length= 100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name


# after this we migrate . We need to transalte Python->sql
