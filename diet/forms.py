from django import forms

from .models import Product, DietItem


# Form for Product model
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        exclude = ('confirmed',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].widget.attrs['class'] = 'form-control'
        self.fields['name'].widget.attrs['placeholder'] = 'Название продукта'
        self.fields['fats'].widget.attrs['class'] = 'form-control'
        self.fields['fats'].widget.attrs['placeholder'] = 'Жиры'
        self.fields['proteins'].widget.attrs['class'] = 'form-control'
        self.fields['proteins'].widget.attrs['placeholder'] = 'Белки'
        self.fields['carbs'].widget.attrs['class'] = 'form-control'
        self.fields['carbs'].widget.attrs['placeholder'] = 'Углеводы'


# Form for DietItem model
class DietItemForm(forms.ModelForm):
    class Meta:
        model = DietItem
        fields = '__all__'