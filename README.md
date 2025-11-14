# Tienda Web - Professional Django Project

## Qué incluye
- Django 4.2 project (tienda_pro) con app `store`
- CRUD completo para Productos y Categorías
- Autenticación (login/logout) y protected dashboard
- Frontend con Bootstrap 5, responsive templates
- Fixtures con datos iniciales (app/fixtures/initial_data.json)
- Tests básicos incluidos
- Dockerfile, Procfile, requirements.txt, .env.example
- WhiteNoise configuration for static files
- Scripts para cargar fixtures

## Instrucciones rápidas (Windows CMD)
1. Crear entorno virtual:
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```
2. Instalar dependencias:
   ```cmd
   pip install -r requirements.txt
   ```
3. Copiar .env:
   ```cmd
   copy .env.example .env
   ```
4. Aplicar migraciones y cargar datos:
   ```cmd
   python manage.py makemigrations
   python manage.py migrate
   python manage.py loaddata app/fixtures/initial_data.json
   ```
5. Crear superusuario (opcional):
   ```cmd
   python manage.py createsuperuser
   ```
6. Ejecutar servidor:
   ```cmd
   python manage.py runserver
   ```
Visitar http://127.0.0.1:8000/

