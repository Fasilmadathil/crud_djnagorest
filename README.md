# HabotConnect Employee Management API

A decent REST API for managing employees, built with Django & Django REST Framework.

## Features
- **CRUD Operations**: Manage Employees.
- **Authentication**: JWT secured endpoints.
- **Filtering**: Filter by Department and Role.
- **Pagination**: 10 results per page.
- **Validation**: Unique emails, required names.

## Prerequisites
- Python 3.10+
- pip

## Quick Start

1.  **Clone/Navigate** to resource folder `crud`.
2.  **Install Dependencies**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    pip install django djangorestframework djangorestframework-simplejwt django-filter
    ```
3.  **Run Migrations**:
    ```bash
    python manage.py migrate
    ```
4.  **Create Admin User**:
    ```bash
    python manage.py createsuperuser
    ```
5.  **Run Server**:
    ```bash
    python manage.py runserver
    ```

## API Endpoints

### Authentication
- `POST /api/token/`: Get Access & Refresh Token.
- `POST /api/token/refresh/`: Refresh Access Token.

### Employees
*Requires Authorization Header: `Bearer <access_token>`*

- `GET /api/employees/` - List all employees (supports `?page=X`, `?department=Y`, `?role=Z`).
- `POST /api/employees/` - Create new employee.
- `GET /api/employees/{id}/` - Retrieve details.
- `PUT /api/employees/{id}/` - Update employee.
- `DELETE /api/employees/{id}/` - Remove employee.

## Testing
Run automated unit tests:
```bash
python manage.py test employees
```
