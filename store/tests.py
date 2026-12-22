from decimal import Decimal
from io import StringIO

from django.core.management import call_command
from django.test import TestCase
from rest_framework.test import APIClient

from .models import Category, Product, TagDiscount


class ProductDiscountApiTests(TestCase):
    def test_product_api_exposes_admin_configured_tag_discount(self):
        category = Category.objects.create(name='Outerwear', slug='outerwear')
        product = Product.objects.create(
            name='Canvas jacket',
            description='Cotton canvas',
            price=Decimal('20.00'),
            tag='Limited',
            category=category,
            image='https://example.com/jacket.jpg',
            stock=10,
        )
        TagDiscount.objects.create(tag='LIMITED', percentage=Decimal('12.50'))

        response = APIClient().get('/api/products/')

        self.assertEqual(response.status_code, 200)
        item = next(result for result in response.data if result['id'] == product.pk)
        self.assertEqual(item['discount'], '12.50')


class StoreSeedCommandTests(TestCase):
    def test_seed_adds_fifty_samples_per_tag_idempotently_and_creates_distinct_discounts(self):
        call_command('seed_store', stdout=StringIO())
        first_total = Product.objects.count()

        for tag in ('Bestseller', 'Essential', 'New', 'Limited'):
            self.assertEqual(Product.objects.filter(tag=tag, name__contains=' Sample ').count(), 50)

        self.assertEqual(
            dict(TagDiscount.objects.values_list('tag', 'percentage')),
            {
                'Bestseller': Decimal('10.00'),
                'Essential': Decimal('20.00'),
                'New': Decimal('70.00'),
                'Limited': Decimal('90.00'),
            },
        )

        call_command('seed_store', stdout=StringIO())
        self.assertEqual(Product.objects.count(), first_total)
