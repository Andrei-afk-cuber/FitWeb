from django.db import models
from datetime import date
from django.utils import timezone

# product model
class Product(models.Model):
    name = models.CharField(verbose_name="Название", max_length=100)
    fats = models.FloatField(verbose_name="Жиры на 100г")
    proteins = models.FloatField(verbose_name="Белки на 100г")
    carbs = models.FloatField(verbose_name="Углеводы на 100г")
    confirmed = models.BooleanField(default=False)

    @property
    def calories(self):
        return round(self.fats * 9 + self.proteins * 4 + self.carbs * 4, 1)

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"

    def __str__(self):
        return self.name


# diet model
class Diet(models.Model):
    user = models.ForeignKey('authentication.User', on_delete=models.CASCADE)
    date = models.DateField(default=date.today)
    time = models.TimeField(default=timezone.now)

    class Meta:
        verbose_name = "Рацион"
        verbose_name_plural = "Рационы"

    def __str__(self):
        return f'user {self.user.id} - {self.date} - {self.time}'

# diet item model
class DietItem(models.Model):
    diet = models.ForeignKey(Diet, verbose_name="Прием пищи", on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, verbose_name="Продукт", on_delete=models.CASCADE, related_name='diet_items')
    weight = models.FloatField(verbose_name='Вес в граммах')

    class Meta:
        verbose_name = "Продукт в диете"
        verbose_name_plural = "Продукты в диете"

    @property
    def calories(self):
        return round(self.product.calories * self.weight / 100)

    @property
    def proteins(self):
        return round(self.product.proteins * self.weight / 100, 1)

    @property
    def carbs(self):
        return round(self.product.carbs * self.weight / 100, 1)

    @property
    def fats(self):
        return round(self.product.fats * self.weight / 100, 1)

    def __str__(self):
        return f'{self.id}'