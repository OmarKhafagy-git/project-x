from django.contrib import admin

from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "size", "category", "price", "available", "updated_at"]
    list_editable = ["price", "available"]
    list_filter = ["category", "available"]
    search_fields = ["name", "code"]