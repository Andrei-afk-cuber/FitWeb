from django.urls import path

from .views import DietView, DietCreateView

urlpatterns = [
    path('', DietView.as_view(), name='diet-page'),
    path('create/', DietCreateView.as_view(), name='diet-create')
]