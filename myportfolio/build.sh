#!/usr/bin/env bash
set -o errexit
# cd myportfolio  <-- uncomment if manage.py is inside a subfolder rather than the repo root
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py create_deploy_superuser || true
python manage.py migrate
exec gunicorn myportfolio.wsgi --bind 0.0.0.0:${PORT:-8000}