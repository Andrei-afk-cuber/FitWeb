from datetime import datetime, timedelta
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import transaction
from django.db.models import Sum, F
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, View, CreateView, DeleteView

from .models import Diet, Product, DietItem
from .forms import ProductForm, DietItemForm
from .utils import parse_diet_item


# Index diet view
class DietView(LoginRequiredMixin, ListView):
    model = Diet
    template_name = "diet/index.html"
    context_object_name = "diets"

    def get_queryset(self):
        queryset = Diet.objects.prefetch_related(
            "items",
            "items__product"
        ).filter(user=self.request.user).order_by("time")

        date = self.request.GET.get("date", datetime.today())

        # Filtering by date
        if date == "today":
            queryset = queryset.filter(date__exact=date)
        elif date == "yesterday":
            queryset = queryset.filter(date__exact=datetime.today() - timedelta(days=1))

        return queryset

    # Getting total statistics
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Get stats
        stats = DietItem.objects.filter(
            diet__in=self.get_queryset()
        ).aggregate(
            total_proteins=Sum(F("weight") * F("product__proteins") / 100),
            total_fats=Sum(F("weight") * F("product__fats") / 100),
            total_carbs=Sum(F("weight") * F("product__carbs") / 100),
            total_calories=Sum(F("weight") * (F("product__proteins") * 4 + F("product__fats") * 9 + F("product__carbs") * 4) / 100),
        )

        try:
            context["proteins"] = round(stats.get("total_proteins", 0))
            context["fats"] = round(stats.get("total_fats", 0))
            context["carbs"] = round(stats.get("total_carbs", 0))
            context["calories"] = round(stats.get("total_calories", 0))
        except:
            context["proteins"] = 0
            context["fats"] = 0
            context["carbs"] = 0
            context["calories"] = 0

        return context

# Add item to diet view
class DietCreateView(LoginRequiredMixin, View):
    def get(self, request):
        # load products for set at select box
        products = Product.objects.all()
        return render(request, "diet/add-diet-item.html", {"products": products})

    def post(self, request):
        data = request.POST.copy()

        if "csrfmiddlewaretoken" in data:
            del data["csrfmiddlewaretoken"]

        items = parse_diet_item(data)

        if items:
            # create diet object
            diet = Diet.objects.create(user=request.user)

            # create all diet objects
            for item in items:
                item_form = DietItemForm(data={"diet": diet, **item})

                if item_form.is_valid():
                    item_form.save()

        return redirect("diet-page")


# Delete Diet view
class DietDeleteView(UserPassesTestMixin, DeleteView):
    model = Diet
    success_url = reverse_lazy("diet-page")

    def test_func(self):
        return self.request.user == self.get_object().user

    def handle_no_permission(self):
        redirect_url = reverse_lazy("diet-page")

    def get(self, request, *args, **kwargs):
        return self.delete(request, *args, **kwargs)


# Delete DietItem view
class DietItemDeleteView(LoginRequiredMixin, DeleteView):
    model = DietItem
    success_url = reverse_lazy("diet-page")

    def get(self, request, *args, **kwargs):
        return self.delete(request, *args, **kwargs)

    # Override for delete empty diets
    def delete(self, request, *args, **kwargs):
        item = self.get_object()
        diet = item.diet

        with transaction.atomic():
            item.delete()

            # Delete diet if it haven't got any items
            if not diet.items.exists():
                diet.delete()

        return redirect("diet-page")


# Create product view
class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = "diet/add-product.html"
    success_url = reverse_lazy("diet-create")