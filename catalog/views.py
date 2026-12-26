from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Product

PRODUCTS_PER_PAGE = 20


def home(request):
    return render(request, "catalog/home.html", {"categories": Product.Category.choices})


def product_list(request):
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    only_available = request.GET.get("available") == "1"

    products = Product.objects.order_by("name", "pk")
    if q:
        products = products.filter(name__icontains=q)
    if category:
        products = products.filter(category=category)
    if only_available:
        products = products.filter(available=True)

    page = Paginator(products, PRODUCTS_PER_PAGE).get_page(request.GET.get("page"))

    return render(request, "catalog/product_list.html", {
        "products": page,
        "categories": Product.Category.choices,
        "q": q,
        "category": category,
        "only_available": only_available,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "catalog/product_detail.html", {"product": product})


def about(request):
    return render(request, "catalog/about.html")
