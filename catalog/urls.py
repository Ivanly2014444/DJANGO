from django.urls import path
from catalog.apps import CatalogConfig
from catalog.views import  ProductListView, ProductDetailView, ProductCreateView, ContactView

app_name = CatalogConfig.name

urlpatterns = [
    path("", ProductListView.as_view(), name="products_list"),
    path("products/<int:pk>/",ProductDetailView.as_view(), name="product_detail"),
    path("products/create/", ProductCreateView.as_view(), name="product_create"),
    path("contacts/", ContactView.as_view(), name="contact"),
]
