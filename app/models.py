from django.db import models

# Create your models here.
class ProductDetailTable(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    text = models.TextField()

class ProductDetail(models.Model):
    image = models.ImageField()
    title = models.CharField(max_length=100)
    text = models.TextField()

class AloqaForm(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    topic = models.CharField(max_length=100)
    text = models.TextField()