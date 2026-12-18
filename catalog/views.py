
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, View, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin

from catalog.forms import ProductForm
from catalog.models import Product

class ContactView(View):

    def get(self,request):
        return render(request, "contact.html")

    def post(self,request):
        name = self.request.POST.get("name")
        phone = self.request.POST.get("phone")
        message = self.request.POST.get("message")
        print(f"Новое обращение! Имя: {name}, Телефон: {phone}, Сообщение: {message}")
        return render(request, "contact.html", {"success": True})


class ProductListView(ListView):
    model = Product
    template_name = 'products_list.html'
    context_object_name = 'products'


class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'

class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    template_name = 'product_form.html'
    success_url = reverse_lazy("catalog:products_list")
    form_class = ProductForm

class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    template_name = 'product_form.html'
    success_url = reverse_lazy("catalog:products_list")
    form_class = ProductForm

class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'product_confirm_delete.html'
    success_url = reverse_lazy("catalog:products_list")


