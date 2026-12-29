from django.contrib import admin
from . import models
# Register your models here.

admin.site.register(models.Product)
admin.site.register(models.BarCode)
admin.site.register(models.ReviewProduct)
admin.site.register(models.Category)