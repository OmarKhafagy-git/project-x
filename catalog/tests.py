from io import StringIO

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Product


class ProductPagesTests(TestCase):
    """Django runs these on a separate empty database, never on the real one."""

    def setUp(self):
        self.shampoo = Product.objects.create(
            code="1", name="Baby shampoo", size="200 ml",
            category="baby", price=95, available=True,
        )
        self.cream = Product.objects.create(
            code="2", name="Hand cream", size="75 ml",
            category="skin", price=70, available=False,
        )
        self.url = reverse("product_list")

    def test_all_pages_open(self):
        for name in ["home", "product_list", "about"]:
            self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_search_finds_the_right_product(self):
        page = self.client.get(self.url, {"q": "CREAM"})
        self.assertContains(page, "Hand cream")
        self.assertNotContains(page, "Baby shampoo")

    def test_available_only_hides_the_rest(self):
        page = self.client.get(self.url, {"available": "1"})
        self.assertContains(page, "Baby shampoo")
        self.assertNotContains(page, "Hand cream")

    def test_type_filter(self):
        page = self.client.get(self.url, {"category": "baby"})
        self.assertContains(page, "Baby shampoo")
        self.assertNotContains(page, "Hand cream")

    def test_product_page_shows_the_price(self):
        page = self.client.get(reverse("product_detail", args=[self.shampoo.pk]))
        self.assertContains(page, "EGP 95")

    def test_unknown_product_gives_404(self):
        page = self.client.get(reverse("product_detail", args=[999999]))
        self.assertEqual(page.status_code, 404)

    def test_list_is_split_into_pages(self):
        call_command("add_examples", stdout=StringIO())
        first = self.client.get(self.url)
        self.assertEqual(len(first.context["products"]), 20)
        self.assertContains(first, "202 products")
        last = self.client.get(self.url, {"page": 11})
        self.assertEqual(len(last.context["products"]), 2)

    def test_next_page_keeps_the_search(self):
        call_command("add_examples", stdout=StringIO())
        page = self.client.get(self.url, {"q": "baby"})
        self.assertContains(page, "q=baby&amp;page=2")
