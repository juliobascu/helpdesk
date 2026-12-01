#!/usr/bin/env bash
# Build para Render: instala, junta estáticos, migra y crea un usuario demo.
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
python seed_demo.py
