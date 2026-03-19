### Setup
```bash
uv init --no-package --python 3.15 myproject
cd myproject
rm main.py

uv add django djangorestframework drf-spectacular django-filter makedown gunicorn whitenoise "psycopg[binary]"
uv add --dev pytest pytest-django djangorestframework-stubs

uv run django-admin startproject config .

# Convert config/settings.py into a settings package
mkdir config/settings
mv config/settings.py config/settings/base.py
touch config/settings/{__init__,development,production}.py

mkdir -p scripts container
touch config/schema.py \
      scripts/manage_admin.py \
      container/Dockerfile container/compose.yaml \
      .env.example .dockerignore

cp .env.example .env
printf '\n.env\ndb.sqlite3\nstaticfiles/\n' >> .gitignore

uv run --env-file .env python manage.py migrate
uv run --env-file .env python manage.py check

uv run --env-file .env python scripts/manage_admin.py

uv run --env-file .env python manage.py runserver

mkdir -p common/{api,models,middleware}
touch common/api/{__init__,pagination,exceptions,response,filters}.py
touch common/models/{__init__,timestamped,soft_delete}.py
touch common/middleware/{__init__,request_logging,cors}.py
```