
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import add_product


class StaticViewSitemap(Sitemap):

    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return [
            'home',
            'products',
            'About',
            'contact',
            'review',
        ]

    def location(self, item):
        return reverse(item)


class ProductSitemap(Sitemap):

    changefreq = 'weekly'
    priority = 0.9

    def items(self):
        return add_product.objects.all()

    def location(self, obj):
        return reverse(
            'Flower_detales',
            args=[obj.id]
        )
