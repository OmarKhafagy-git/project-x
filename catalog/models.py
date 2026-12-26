from django.core.validators import MinValueValidator
from django.db import models


class Product(models.Model):
    class Category(models.TextChoices):
        SKIN = "skin", "Skin care"
        BABY = "baby", "Baby care"
        TEETH = "teeth", "Teeth"
        FIRST_AID = "first_aid", "First aid"

    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    size = models.CharField(max_length=50, blank=True)
    category = models.CharField(max_length=20, choices=Category.choices)
    price = models.DecimalField(
        max_digits=8, decimal_places=2, validators=[MinValueValidator(0)]
    )
    available = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name