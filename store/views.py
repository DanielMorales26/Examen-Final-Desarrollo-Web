from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Categoria, Producto
from .forms import CategoriaForm, ProductoForm

def home(request):
    productos = Producto.objects.select_related('categoria').all()[:12]
    return render(request, 'store/home.html', {'productos': productos})

def listar_productos(request):
    productos = Producto.objects.select_related('categoria').all()
    return render(request, 'store/product_list.html', {'productos': productos})

def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    return render(request, 'store/product_detail.html', {'producto': producto})

@login_required
def dashboard(request):
    total_prod = Producto.objects.count()
    total_cat = Categoria.objects.count()
    return render(request, 'store/dashboard.html', {'total_prod': total_prod, 'total_cat': total_cat})

# CRUD categorias (simple)
def listar_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'store/category_list.html', {'categorias': categorias})

def crear_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_categorias')
    else:
        form = CategoriaForm()
    return render(request, 'store/category_form.html', {'form': form})

def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('listar_productos')
    else:
        form = ProductoForm()
    return render(request, 'store/product_form.html', {'form': form})
