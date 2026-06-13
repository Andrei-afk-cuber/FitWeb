from django.db import models
from django.db.models import Sum, F


# product model
class Product(models.Model):
    name = models.CharField(verbose_name="Название", max_length=100)
    fats = models.IntegerField(verbose_name="Жиры на 100г")
    proteins = models.IntegerField(verbose_name="Белки на 100г")
    carbs = models.IntegerField(verbose_name="Углеводы на 100г")
    confirmed = models.BooleanField(default=False)

    @property
    def calories(self):
        return self.fats * 9 + self.proteins * 4 + self.carbs * 4

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"

    def __str__(self):
        return self.name


# diet model
class Diet(models.Model):
    created_at = models.DateTimeField()
    user = models.ForeignKey('authentication.User', on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Рацион"
        verbose_name_plural = "Рационы"

    def __str__(self):
        return f'user {self.user.id} - {self.created_at}'

# diet item model
class DietItem(models.Model):
    diet = models.ForeignKey(Diet, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='diet_items')
    weight = models.FloatField(verbose_name='Вес в граммах')

    class Meta:
        verbose_name = "Продукт в диете"
        verbose_name_plural = "Продукты в диете"