# CrossFit Park Hill – Django Project Foundation

A Week 1 foundation for a gym management website built with Django. It includes nine modular Django apps, SQLite configuration, shared templates, responsive public pages, basic account registration/login/logout, and GitHub hygiene files.

## Included applications

- `core` – Home, About, Contact and signed-in dashboard
- `accounts` – Django authentication views and registration form
- `members` – Member module foundation
- `trainers` – Trainer module foundation
- `membership` – Membership module foundation
- `classes` – Class module foundation
- `reservations` – Reservation module foundation
- `attendance` – Attendance module foundation
- `administration` – Administration module foundation

The latter seven module pages are protected starter pages. Their full business models and workflows are intentionally left for their respective development tasks.

## Requirements

- Python 3.10+
- pip

## Setup (Windows)

```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
py manage.py check
py manage.py makemigrations
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Setup (macOS/Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Important configuration

Edit `.env` and set a strong, private `DJANGO_SECRET_KEY`. Keep `.env`, `db.sqlite3`, private uploads and virtual environments out of Git. `.env.example` is safe to commit because it contains only a placeholder.

SQLite is configured for local development. Before production deployment, configure a production database, secure environment variables, HTTPS, allowed hosts, static-file collection/storage, backups and an appropriate deployment server.

## URL map

- `/` – Home
- `/about/` – About
- `/contact/` – Contact information placeholders
- `/accounts/login/` – Login
- `/accounts/register/` – Registration
- `/accounts/logout/` – Logout (POST)
- `/dashboard/` – Authenticated dashboard
- `/members/`, `/trainers/`, `/membership/`, `/classes/`, `/reservations/`, `/attendance/`, `/administration/` – Authenticated module foundations
- `/django-admin/` – Django admin

## Week 1 verification

Run:

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py test
```

Then start the server and manually check the listed pages, registration/login, mobile navigation and static CSS/JS. Responsive behavior should also be checked in browser device emulation.

## Client information to confirm

The Contact page deliberately contains placeholders for gym-approved email, phone and address. Replace these only with details supplied and approved by the client. Add the official logo and approved brand assets when provided.

## Week 1 testing and bug fixing

A test suite and detailed execution record are included in `WEEK1_TESTING_REPORT.md`.

Run the checks from the project root after installing `requirements.txt`:

```bash
python manage.py check
python manage.py makemigrations --check
python manage.py migrate --check
python manage.py test
```

The test suite covers public pages, contact form validation and persistence, registration, login/logout, authenticated module pages, reservation uniqueness, and staff-only administration. See the report for the exact execution status and checks that still require a local browser/runtime.
