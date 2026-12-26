# CrossFit Park Hill — Week 1 Testing & Bug-Fixing Report

**Scope:** Week 1 project foundation, public pages, contact form, account registration/login/logout, authenticated module landing pages, administration access control, project configuration, and responsive stylesheet review.

**Review date:** 24 December 2026  
**Project:** Django / SQLite  
**Test framework added:** Django `TestCase` and Django test client

## 1. Executive summary

The supplied project archive was inspected and improved. Automated Django test cases were added for public pages, contact form validation and persistence, registration, authentication, logout, protected module pages, reservation uniqueness, and staff-only administration. Missing module landing templates were added. An actual contact form and database-backed `ContactMessage` model were added because the supplied Contact page previously contained only placeholder contact details and no submission workflow.

**Execution limitation:** Django is not installed in the available build environment. Installing the dependencies was attempted, but the package index could not be reached because network name resolution was unavailable. Therefore Django runtime commands (`manage.py check`, migrations, and `manage.py test`) and real browser/device testing could not be executed here. They are explicitly marked *not executed*, not passed. The Python source files did pass Python compilation and AST parsing.

## 2. Project areas inspected

- Django project settings and root URL configuration
- All nine registered applications: `core`, `accounts`, `members`, `trainers`, `membership`, `classes`, `reservations`, `attendance`, and `administration`
- Models, forms, views, URL patterns, templates, static CSS and JavaScript
- SQLite configuration, environment sample, and Git ignore rules

## 3. Bugs and gaps identified and changes made

| Area | Finding in supplied project | Change made |
|---|---|---|
| Contact page | Contact page displayed placeholder details only; no form or submission handling existed | Added validated `ContactForm`, database-backed `ContactMessage`, success message/redirect, and admin registration |
| Module pages | Six member-facing module views referenced templates that were absent | Added reusable-style landing templates for members, trainers, membership, classes, reservations, and attendance |
| Administration access | Administration landing view required login but did not restrict access to staff | Changed access rule to require an authenticated staff user |
| Automated coverage | Most application `tests.py` files contained placeholders only | Added test cases for core, accounts, protected modules, reservations, and administration |
| Database migrations | Initial model migrations were absent despite models existing in several apps | Added initial migrations for the defined models across the project apps |
| Production settings | Production mode could fall back to a known development secret key | Require `DJANGO_SECRET_KEY` when `DEBUG=False`; added secure cookie, SSL redirect, content-type, referrer, and frame defaults in production mode |

## 4. Automated test coverage added

| Test area | Coverage added | Execution status |
|---|---|---|
| Public pages | Home, About, Contact response checks | Not executed — Django unavailable |
| Contact form | Valid save, required fields, invalid email, no save on invalid input | Not executed — Django unavailable |
| Registration | Valid registration, password hashing, duplicate username/email, invalid email, mismatched passwords | Not executed — Django unavailable |
| Authentication | Valid login, invalid login, logout POST, logout GET restriction | Not executed — Django unavailable |
| Dashboard | Anonymous redirect and authenticated access | Not executed — Django unavailable |
| Member/trainer/membership/classes/reservations/attendance pages | Anonymous redirect and authenticated page response | Not executed — Django unavailable |
| Administration | Anonymous redirect, regular-user denial, staff access | Not executed — Django unavailable |
| Database constraint | Duplicate reservation for same member and class rejected by unique constraint | Not executed — Django unavailable |

## 5. Static checks actually performed

| Check | Result | Evidence / note |
|---|---|---|
| Python compilation | PASS | `python -m compileall -q .` completed successfully |
| Python AST parsing | PASS | All `.py` files parsed successfully |
| Dependency installation | BLOCKED | `pip install -r requirements.txt` could not reach package index (DNS/network unavailable) |
| Django system check | NOT EXECUTED | Requires Django installation |
| Migration consistency | NOT EXECUTED | Requires Django installation |
| Django automated test suite | NOT EXECUTED | Requires Django installation |
| Browser/device testing | NOT EXECUTED | No browser automation/runtime was available in this environment |

## 6. Responsive and navigation review

The existing stylesheet contains a mobile breakpoint at `max-width: 760px`, a collapsible navigation menu, and responsive grid changes. Contact form styles were added with a matching mobile single-column layout. Module templates use the shared `base.html` and named URL routes. This is a source-level review only; desktop, tablet, and mobile rendering still needs to be confirmed in a browser.

## 7. Run the full verification locally

From the project root, activate the virtual environment and install dependencies, then run:

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
# source venv/bin/activate
pip install -r requirements.txt
python manage.py check
python manage.py makemigrations --check
python manage.py migrate --check
python manage.py showmigrations
python manage.py test
```

For a clean local database, run `python manage.py migrate` before starting the server. To test the site manually, run `python manage.py runserver` and check public pages, registration, login/logout, contact submission, all authenticated module pages, and staff-only administration. Use browser responsive/device emulation at common desktop, tablet, and mobile widths.

## 8. Remaining work / release gate

- Install dependencies in an environment with package-index access.
- Execute all Django checks and the complete test suite; fix any runtime failures and rerun.
- Verify migrations against a clean SQLite database.
- Perform browser-based responsive and navigation checks.
- Replace bracketed gym contact placeholders with client-approved details before public launch.
- Configure a real production secret key, allowed hosts, HTTPS, and email delivery settings before deployment.

## 9. Final status

The project archive has been updated with source fixes, missing templates, migrations, automated tests, and this report. Static Python validation passed. **The task is not certified as fully runtime-tested yet** because Django could not be installed in the execution environment; the runtime and browser checks above remain release-gating steps.
