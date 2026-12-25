# Prince Kumar Dubey - Portfolio (Django)

## Local run
```
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```
Open http://127.0.0.1:8000

## Content badalna
Saara text `core/content.py` mein hai (jobs, skills, links, highlights).
Phone number dikhana ho to `show_phone` ko `True` kar dein.
Resume PDF replace karna ho to `core/static/core/Prince_Dubey_Resume.pdf` badal dein.

## Deploy (Render / Railway / PythonAnywhere)
Environment variables:
- DJANGO_SECRET_KEY = koi lamba random string
- DJANGO_DEBUG = 0
- DJANGO_ALLOWED_HOSTS = your-domain.com

Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
Start command: `gunicorn config.wsgi`
