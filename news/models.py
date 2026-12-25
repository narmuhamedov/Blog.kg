from django.db import models

# Create your models here.

GATEGORY_NEWS = (
    ('IT', 'IT'),
    ('Бизнес', 'Бизнес'),
    ('Жизнь', 'Жизнь')
)

class News(models.Model):
    title = models.CharField(max_length=100)
    image_1 = models.ImageField(upload_to='news/')
    image_2 = models.ImageField(upload_to='news/', blank=True)
    description = models.TextField()
    category_news = models.CharField(max_length=100, choices=GATEGORY_NEWS)
    author = models.CharField(max_length=50, default='Иванов Иван')
    created_at = models.DateField(auto_now_add=True, null=True)

    def __str__(self):
        return self.title
        


#null=True, используется в тех случаях если мы после миграции, 
# забыли добавить какое либо новое поле, 
# или же старое поле решили изменить в названии
# и после этого обязательно проводим миграции
#python manage.py makemigrations
#python manage.py migrate  

#models.URLField - работает только для ссылки!
#models.FloatField - работает для вставки числа с плавающая точка
#models.BooleanField - для обработки какой либо транзации
#models.EmailField - для почты, работает только с символом @
#models.FileField - для загрузки файлов!
#models.PositiveIntegerField - только положительные числа!


