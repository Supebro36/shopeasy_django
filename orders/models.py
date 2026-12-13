from django.db import models
from accounts.models import Account
# Create your models here.
from django.conf import settings
from products.models import Product

class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending","Pending"
        DELIVERED = "delivered","Delivered"
        CANCELED = "canceled","Canceled"

    customers=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
    )

    status=models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # def __str__(self):
    #     return self.name


class OrderItem(models.Model):
    order=models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name=-"items",
    )

    product=models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
    )

    quantity=models.PositiveIntegerField()

    def line_total(self):
        return self.product.price * self.quantity
