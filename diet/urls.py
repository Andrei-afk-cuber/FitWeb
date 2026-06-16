from django.urls import path

from .views import DietView, DietCreateView, ProductCreateView, DietItemDeleteView, DietDeleteView

urlpatterns = [
    path('', DietView.as_view(), name='diet-page'),
    path('create/', DietCreateView.as_view(), name='diet-create'),
    path('product/create/', ProductCreateView.as_view(), name='product-create'),
    path('diet-item/<int:pk>/delete/', DietItemDeleteView.as_view(), name='diet-item-delete'),
    path('<int:pk>/delete/', DietDeleteView.as_view(), name='diet-delete'),
]