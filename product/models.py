from django.db import models

# Create your models here.
class Brand(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)
    parent_category = models.ForeignKey(
        'self',
        null = True,
        blank = True,
        on_delete = models.SET_NULL,
        related_name='subcategories'
    )

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)  
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)  
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)  
    stock_quantity = models.PositiveIntegerField()
    url = models.URLField() 

    def __str__(self):
        return self.name
