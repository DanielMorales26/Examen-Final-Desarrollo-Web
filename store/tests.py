from django.test import TestCase
from .models import Categoria, Producto

class SimpleModelsTest(TestCase):
    def test_create_categoria_producto(self):
        c = Categoria.objects.create(nombre='Test', descripcion='Desc')
        p = Producto.objects.create(nombre='P', precio=10.0, stock=1, categoria=c)
        self.assertEqual(str(c), 'Test')
        self.assertEqual(str(p), 'P')
