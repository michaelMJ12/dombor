
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from MachineApp.views import PRODUCTS



class ProductSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8
    protocol = "https"

    def items(self):
        return list(PRODUCTS.keys())

    def location(self, slug):
        return reverse("product_detail", kwargs={"slug": slug})

