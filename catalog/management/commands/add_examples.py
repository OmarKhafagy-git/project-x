"""Adds 200 made-up products, so the site feels like a real pharmacy.

Run it with:   python manage.py add_examples
Remove them:   python manage.py add_examples --remove
"""
from decimal import Decimal

from django.core.management.base import BaseCommand

from catalog.models import Product

ML = ["50 ml", "100 ml", "200 ml", "400 ml"]
PIECES = ["10 pieces", "20 pieces", "50 pieces", "100 pieces"]
SIZES = ["Small", "Medium", "Large", "Extra large"]
PACKS = ["1 piece", "2 pieces", "3 pieces", "4 pieces"]

# type of product: (name, price of the smallest size, the four sizes)
EXAMPLES = {
    "skin": [
        ("Face wash", 60, ML), ("Face cream", 85, ML), ("Night cream", 95, ML),
        ("Body lotion", 55, ML), ("Foot cream", 50, ML), ("Shower gel", 40, ML),
        ("Aloe vera gel", 45, ML), ("Micellar water", 65, ML), ("Hand wash", 25, ML),
        ("Body oil", 70, ML), ("Hair conditioner", 45, ML), ("Hair oil", 50, ML),
        ("Cotton pads", 15, PIECES), ("Face wipes", 20, PIECES),
    ],
    "baby": [
        ("Baby lotion", 45, ML), ("Baby oil", 40, ML), ("Baby bath", 50, ML),
        ("Baby cream", 48, ML), ("Baby sunscreen", 120, ML), ("Baby cologne", 35, ML),
        ("Baby cotton buds", 12, PIECES), ("Baby bibs", 45, PACKS),
        ("Baby bottle", 75, PACKS), ("Pacifier", 40, PACKS), ("Baby spoon", 25, PACKS),
        ("Baby diaper pants", 95, SIZES),
    ],
    "teeth": [
        ("Whitening toothpaste", 45, ML), ("Kids toothpaste", 35, ML),
        ("Mint toothpaste", 40, ML), ("Herbal toothpaste", 42, ML),
        ("Mouthwash", 40, ML), ("Kids mouthwash", 38, ML),
        ("Medium toothbrush", 25, PACKS), ("Kids toothbrush", 20, PACKS),
        ("Travel toothbrush", 30, PACKS), ("Toothbrush cover", 10, PACKS),
        ("Floss picks", 18, PIECES), ("Interdental brushes", 35, PIECES),
    ],
    "first_aid": [
        ("Waterproof plasters", 15, PIECES), ("Kids plasters", 18, PIECES),
        ("Gauze pads", 20, PIECES), ("Disposable gloves", 25, PIECES),
        ("Face masks", 20, PIECES), ("Cotton balls", 12, PIECES),
        ("Knee support", 110, SIZES), ("Ankle support", 95, SIZES),
        ("Wrist support", 80, SIZES), ("Elbow support", 90, SIZES),
        ("Elastic bandage", 22, PACKS), ("Medical tape", 15, PACKS),
    ],
}

# The bigger the size, the higher the price.
TIMES = [Decimal("1"), Decimal("1.6"), Decimal("2.6"), Decimal("4.2")]
SAME_PRICE = [Decimal("1")] * 4


def example_products():
    number = 0
    for category, items in EXAMPLES.items():
        for name, price, sizes in items:
            times = SAME_PRICE if sizes is SIZES else TIMES
            for size, multiply in zip(sizes, times):
                number += 1
                yield Product(
                    code=f"EX{number:03}",
                    name=name,
                    size=size,
                    category=category,
                    price=round(price * multiply),
                    available=number % 6 != 0,  # every 6th one is not available
                )


class Command(BaseCommand):
    help = "Add 200 made-up products, or remove them with --remove"

    def add_arguments(self, parser):
        parser.add_argument("--remove", action="store_true")

    def handle(self, *args, **options):
        codes = [product.code for product in example_products()]
        if options["remove"]:
            Product.objects.filter(code__in=codes).delete()
            self.stdout.write("Example products removed.")
        else:
            # ignore_conflicts: running it twice does not add them twice
            Product.objects.bulk_create(example_products(), ignore_conflicts=True)
            self.stdout.write("Example products are in.")
        self.stdout.write(f"Products in the database: {Product.objects.count()}")
