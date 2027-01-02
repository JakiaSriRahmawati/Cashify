from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import Category, Product
from django.contrib.auth.decorators import user_passes_test

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            if user.is_staff:
                login(request, user)
                return redirect('dashboard')

        return render(request, 'store/login.html', {
            'error': 'Username atau password salah.'
        })
    return render(request, 'store/login.html')

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('admin_login')

    return render(request, 'store/dashboard.html')

def admin_logout(request):
    if request.method == 'POST':
        logout(request)

    return redirect('admin_login')


@user_passes_test(lambda user: user.is_staff, login_url='admin_login')
def category_list(request):
    categories = Category.objects.all()

    return render(request, 'store/category_list.html', {
        'categories': categories
    })


@user_passes_test(lambda user: user.is_staff, login_url='admin_login')
def product_list(request):
    products = Product.objects.all()

    return render(request, 'store/product_list.html', {
        'products': products
    })


@user_passes_test(lambda user: user.is_staff, login_url='admin_login')
def category_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')

        Category.objects.create(
            name=name,
            created_by=request.user
        )

        return redirect('category_list')
    return render(request, 'store/category_create.html')


@user_passes_test(lambda user: user.is_staff, login_url='admin_login')
def category_update(request, id):
    category = Category.objects.get(id=id)

    if request.method == 'POST':
        category.name = request.POST.get('name')
        category.save()

        return redirect('category_list')

    return render(request, 'store/category_update.html', {
        'category': category
    })