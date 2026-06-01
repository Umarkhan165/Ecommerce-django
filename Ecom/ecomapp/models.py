from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Ecommerce(models.Model):
    prod_name = models.CharField( max_length=250)
    prod_desc = models.CharField( max_length=250)
    prod_rate = models.CharField( max_length=250)
    price = models.CharField( max_length=250)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.prod_name
    
class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Ecommerce, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total_price(self):
        return float(self.product.price) * self.quantity