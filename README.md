# SS India Roofing: Django CRUD Web Application

A full-stack web application for a roofing sheet manufacturer in Madurai.
Visitors can browse products and services, book appointments and send enquiries.
Staff manage everything from a protected dashboard.

**Live site:** https://axwin.pythonanywhere.com

## Features
- Public home page: products, services, appointment booking, enquiry form
- User sign-up, login, logout and profile image upload
- Staff dashboard with live counts and status breakdowns
- Full CRUD for Products, Services and Enquiries
- Appointment management: list, view, change status, delete
- Search, status filters and pagination on list pages
- Flash messages for every create, update and delete

## Tech stack
Python 3.12, Django, SQLite, Bootstrap 5, Font Awesome

## Run locally
```bash
git clone https://github.com/AxwinX/django_roof.git
cd django_roof
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/ and log in as the superuser to reach `/manage/`.

## Project structure
```
ss_roofing/   project settings and root URLs
roofing/      app: models, views, forms, urls, management commands
templates/    HTML templates (base_admin.html is the shared staff layout)
static/       CSS, JS and images
```

## Git workflow
Work is done on feature branches and merged into `main`, with small commits
describing each change.