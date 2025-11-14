@echo off
echo Activando entorno virtual y cargando fixtures...
call venv\Scripts\activate
python manage.py loaddata store/fixtures/initial_data.json
echo Listo.
