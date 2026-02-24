from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver



class Profile(models.Model):

    ROLE_CHOICES = [
        ('admin', 'Администратор'),
        ('manager', 'Менеджер'),
        ('client', 'Авторизированный клиент'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

class Supplier(models.Model):
    name = models.CharField(max_length=254)

    def __str__(self):
        return self.name

class Manufacturer(models.Model):
    name = models.CharField(max_length=254)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=254)

    def __str__(self):
        return self.name

class PickupPoint(models.Model):
    address = models.TextField()

    def __str__(self):
        return self.address

class Product(models.Model):
    article = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=255)
    unit = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    discount = models.IntegerField(default=0)
    stock = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='products/')
    

    def final_price(self):
        return self.price * (100 - self.discount) / 100

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS_CHOICES = [
        ('Новый', 'Новый'),
        ('Завершен', 'Завершен'),
    ]

    order_number = models.IntegerField()
    products = models.ManyToManyField(Product, through='OrderItem')
    order_date = models.DateField()
    delivery_date = models.DateField()
    pickup_point = models.ForeignKey(PickupPoint, on_delete=models.CASCADE)
    client_name = models.CharField(max_length=255)
    code = models.IntegerField()
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)

    def __str__(self):
        return f"Заказ {self.order_number}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)