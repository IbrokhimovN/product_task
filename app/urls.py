from django.urls import path
from . import views

app_name = "app"

urlpatterns = [
    path('categories/', views.CategoryListCreateView.as_view(), name='category_list'),
    path('categories/<int:pk>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('products/', views.ProductListCreateView.as_view(), name='product_list'),
    path('products/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
    path('products/search/', views.ProductSearchView.as_view(), name='search')
]