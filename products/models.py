from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db.models import Avg


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Product(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.FloatField(default=500.23)
    created_at = models.DateField(auto_now_add=True)
    categories = models.ManyToManyField(Category, null=True)

    def average_rating(self):
        result = self.review.aggregate(Avg('mark'))['mark__avg']
        if result is not None:
            return round(result, 1)
        return 0

    def __str__(self):
        return f'{self.title}:{self.price}Ср.Оценка: {self.average_rating()},Категории:{', '.join(i.name for i in self.categories.all())}'


class BarCode(models.Model):
    choice_product = models.OneToOneField(Product, on_delete=models.CASCADE)
    barcode = models.PositiveIntegerField(unique=True, null=True)

    def __str__(self):
        return f'{self.choice_product.title}:{self.barcode}'


class ReviewProduct(models.Model):
    choice_product = models.ForeignKey(Product, on_delete=models.CASCADE, 
                                       related_name='review')
    review = models.TextField(blank=True)
    mark = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.choice_product.title}:{self.mark}'

