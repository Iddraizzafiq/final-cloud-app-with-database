# OnlineCourse — Django mock exam

This project extends IBM's final-cloud-app-with-database starter with a graded exam, submission history in Django admin and a results page. Use Python 3.12 for local development.

```sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py shell < seed_demo.py
python manage.py createsuperuser
python manage.py test
python manage.py runserver
```

Sign in at http://127.0.0.1:8000/admin/ and visit http://127.0.0.1:8000/onlinecourse/ in the same browser. Enroll in Django Fundamentals and submit the mock exam. Each question earns its grade for an exact match. The passing threshold is 80%. The example course contains three 10-point questions.

For a consistent local session across restarts, set DJANGO_SECRET_KEY in your environment. These settings use SQLite and Django debug mode for local development.
