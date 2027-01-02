from django.urls import path
from .import views

urlpatterns = [
    path('login/', views.admin_login, name='admin_login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('kategori/', views.category_list, name='category_list'),
    path('produk/', views.product_list, name='product_list'),
    path('kategori/tambah/', views.category_create, name='category_create'),
    path('kategori/edit/<int:id>/', views.category_update, name='category_update'),
]