from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.views.generic import ListView, View

from .models import Diet, Product


# index diet view
class DietView(LoginRequiredMixin, ListView):
    model = Diet
    template_name = "diet/index.html"
    context_object_name = "diets"

    def get_queryset(self):
        queryset = Diet.objects.prefetch_related(
            "items",
            "items__product"
        ).filter(user=self.request.user).order_by("time")

        # TODO сделать выбор даты
        date = self.request.GET.get("date")

        return queryset

# add item to diet view
class DietCreateView(LoginRequiredMixin, View):
    def get(self, request):
        # load products for set at select box
        products = Product.objects.all()
        return render(request, "diet/add-diet-item.html", {"products": products})

    def post(self, request):
        data = request.POST
        # TODO сделать парсер данных
        return redirect("diet-page")