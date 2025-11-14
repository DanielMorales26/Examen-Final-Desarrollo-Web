#!/bin/bash
source venv/bin/activate
python manage.py loaddata store/fixtures/initial_data.json
echo "Fixtures cargados"
