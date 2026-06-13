from django.contrib import admin

from .models import Product, Diet, DietItem

admin.site.register(Product)
admin.site.register(Diet)
admin.site.register(DietItem)