# Prince Kumar Dubey - Portfolio

## Local run
```
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```
Open http://127.0.0.1:8000


## Deploy (Render / Railway / PythonAnywhere)
Environment variables:
- DJANGO_SECRET_KEY = long string
- DJANGO_DEBUG = 0
- DJANGO_ALLOWED_HOSTS = your-domain.com

Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
Start command: `gunicorn config.wsgi`
