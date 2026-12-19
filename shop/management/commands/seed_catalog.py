import json
from decimal import Decimal
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction

from shop.models import Product

CATALOG = Path(__file__).resolve().parents[2] / "fixtures" / "catalog.json"


class Command(BaseCommand):
    help = "Load the launch catalog from shop/fixtures/catalog.json."

    def handle(self, *args, **options):
        items = json.loads(CATALOG.read_text())
        with transaction.atomic():
            # Start from a clean catalog so a second run does not duplicate products.
            Product.objects.all().delete()
            for item in items:
                Product.objects.create(
                    name=item["name"],
                    description=item["description"],
                    category=item["category"],
                    price=Decimal(item["price"]).quantize(Decimal("1")),
                )
        self.stdout.write(self.style.SUCCESS(f"Loaded {len(items)} products."))
