# SmartCafeteria University Pre-Order System

SmartCafeteria is a Django-based university cafeteria pre-order and queue management system. It lets students register, log in, browse the cafeteria menu pages, track orders, and access role-specific dashboards for kitchen staff and administrators.

The current project is mainly a server-rendered Django web application with HTML templates, static CSS/assets, Django authentication, and an access-key model for staff/admin role control.

## Main Features

- Public landing page with SmartCafeteria branding and navigation.
- User registration and login using Django's built-in `User` model.
- Staff registration with generated access keys.
- Access-key based login routing for staff and admin users.
- Customer pages for menu, cart, profile, order history, order details, notifications, and order tracking.
- Staff pages for dashboard, order management, ready orders, profile, and updates.
- Admin pages for dashboard, menu, orders, reports, settings, profile, and user management.
- Admin user list with role display based on assigned access keys.
- User deletion from the admin users page.

## Screenshots

### Home Page

![Home Page](docs/screenshots/home-page.png)

### Customer Menu

![Customer Menu](docs/screenshots/menu-page.png)

### User Profile

![User Profile](docs/screenshots/user-profile.png)

### Admin Login With Access Key

![Admin Login With Access Key](docs/screenshots/login-admin-key.png)

### Admin Dashboard

![Admin Dashboard](docs/screenshots/admin-dashboard.png)

### Staff Login With Access Key

![Staff Login With Access Key](docs/screenshots/login-staff-key.png)

### Staff Dashboard

![Staff Dashboard](docs/screenshots/staff-dashboard.png)

## Technology Stack

- Python
- Django 6.0.5
- Django REST Framework 3.17.1
- PostgreSQL through `psycopg2-binary`
- HTML templates
- CSS static files

## Project Structure

```text
University pre-order system/
+-- README.md
+-- .gitignore
+-- docs/
|   +-- screenshots/
+-- backend/
|   +-- manage.py
|   +-- db.sqlite3
|   +-- backend/
|   |   +-- settings.py
|   |   +-- urls.py
|   |   +-- asgi.py
|   |   +-- wsgi.py
|   +-- cafeteria/
|   |   +-- models.py
|   |   +-- views.py
|   |   +-- urls.py
|   |   +-- migrations/
|   +-- menu/
|   |   +-- views.py
|   |   +-- urls.py
|   |   +-- templates/
|   +-- accounts/
|   +-- orders/
|   +-- api/
|   +-- templates/
|   |   +-- admin/
|   |   +-- staff/
|   |   +-- *.html
|   +-- static/
|       +-- css/
+-- venv/
```

## Important Apps

### `backend`

The main Django project package. It contains global settings, root URL configuration, ASGI, and WSGI files.

### `cafeteria`

Handles the public website pages, login, logout, registration, and role access keys.

Main model:

- `AccessKey`: stores a unique key, role, related user, usage status, and creation date.

Roles supported by `AccessKey`:

- `admin`
- `staff`
- `user`

### `menu`

Contains most customer, staff, and admin page routes. Most views currently render templates directly.

### `accounts`, `orders`, and `api`

These apps exist but are currently minimal placeholders. They can be expanded later for account-specific logic, order persistence, and API endpoints.

## URL Routes

### Public Routes

| Route | View | Purpose |
| --- | --- | --- |
| `/` | `cafeteria.views.home` | Landing page |
| `/login/` | `cafeteria.views.login_view` | Login page |
| `/register/` | `cafeteria.views.register_view` | Registration page |
| `/logout/` | `cafeteria.views.logout_view` | Logout |
| `/how-it-works/` | `cafeteria.views.how_it_works` | How the system works |

### Customer/Menu Routes

| Route | Purpose |
| --- | --- |
| `/menu/` | Menu page |
| `/menu/profile/` | User profile |
| `/menu/orders/` | Order history |
| `/menu/cart/` | Cart |
| `/menu/notifications/` | Order-ready notification page |
| `/menu/track-order/` | Track order |
| `/menu/order-confirmed/` | Order confirmation |
| `/menu/order-details/` | Order details |

### Staff Routes

| Route | Purpose |
| --- | --- |
| `/menu/staff-dashboard/` | Staff dashboard |
| `/menu/staff-orders/` | Staff order list |
| `/menu/staff-profile/` | Staff profile |
| `/menu/staff-ready/` | Ready orders |
| `/menu/staff-update/` | Update order status |

### Admin Routes

| Route | Purpose |
| --- | --- |
| `/menu/admin-dashboard/` | Admin dashboard |
| `/menu/admin-menu/` | Admin menu management page |
| `/menu/admin-orders/` | Admin orders page |
| `/menu/admin-profile/` | Admin profile |
| `/menu/admin-reports/` | Reports page |
| `/menu/admin-settings/` | Create staff users and access keys |
| `/menu/admin-users/` | View all users and roles |
| `/menu/admin-users/delete/<username>/` | Delete user |

### Django Admin

| Route | Purpose |
| --- | --- |
| `/admin/` | Django admin panel |

## Authentication and Role Flow

The system uses Django's built-in `User` model for accounts.

Normal users can log in with email and password and are redirected to:

```text
/menu/
```

Staff users require an access key and are redirected to:

```text
/menu/staff-dashboard/
```

Admin users require an access key and are redirected to:

```text
/menu/admin-dashboard/
```

Staff accounts can be created from the registration page or from the admin settings page. Admin registration through the public registration form is currently blocked by the backend.

## Database Configuration

The current `backend/backend/settings.py` is configured for PostgreSQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'system',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

There is also a `backend/db.sqlite3` file in the project, but the active settings use PostgreSQL. To run the project without changing settings, create a PostgreSQL database named `food-db` and make sure the configured user and password are correct for your machine.

## Setup Instructions

### 1. Open the Project

```powershell
cd "University pre-order system"
```

### 2. Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

The current virtual environment contains:

```text
asgiref==3.11.1
Django==6.0.5
djangorestframework==3.17.1
psycopg2-binary==2.9.12
sqlparse==0.5.5
tzdata==2026.2
```

If you need to recreate the environment:

```powershell
pip install Django djangorestframework psycopg2-binary
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named:

```text
food-db
```

Then confirm the database credentials in:

```text
backend/backend/settings.py
```

### 5. Run Migrations

```powershell
cd backend
python manage.py migrate
```

### 6. Create a Superuser

```powershell
python manage.py createsuperuser
```

### 7. Start the Development Server

```powershell
python manage.py runserver
```

Open the app at:

```text
http://127.0.0.1:8000/
```

## Useful Development Commands

Run the Django development server:

```powershell
cd backend
python manage.py runserver
```

Create migrations:

```powershell
python manage.py makemigrations
```

Apply migrations:

```powershell
python manage.py migrate
```

Open the Django shell:

```powershell
python manage.py shell
```

Create a superuser:

```powershell
python manage.py createsuperuser
```

## Current System Status

Implemented:

- Django project setup
- Template-based frontend pages
- User registration/login/logout
- Access key model
- Staff key generation
- Staff/admin login routing
- Admin user listing and deletion
- Basic admin dashboard context

Partially implemented or placeholder:

- Menu item database models
- Order database models
- Cart persistence
- Payment handling
- Real-time order tracking
- Notifications
- API endpoints
- Reports and revenue calculations

## Suggested Next Improvements

- Add a `requirements.txt` file for easier installation.
- Move database credentials and `SECRET_KEY` into environment variables.
- Add real models for menu items, carts, orders, order items, payments, and notifications.
- Protect staff and admin pages with login and role checks.
- Add form validation for names and phone number during registration.
- Fix character encoding issues in some template button text and source comments.
- Add tests for registration, login, access-key routing, and admin user management.
- Update `.gitignore` to exclude `venv/`, `__pycache__/`, `.env`, and local database files.

## Notes

This project should only be used as-is for local development or coursework. Before production deployment, update security settings, remove hard-coded credentials, disable `DEBUG`, configure `ALLOWED_HOSTS`, and add proper authorization checks for protected pages.
