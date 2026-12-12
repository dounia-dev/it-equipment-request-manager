# IT Equipment Request & Ticket Management System

A web-based application for managing IT equipment requests and tracking their status through a structured ticket management workflow.

## Screenshots

### Login
![Login](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Create a New Ticket
![New Ticket](screenshots/new-ticket.png)

### Ticket Details
![Ticket Details](screenshots/ticket-detail.png)

## Features

- User authentication and role-based access control.
- Three user roles: Admin, User, and Supplier.
- Create and manage IT equipment requests.
- Admin approval and rejection of requests.
- Supplier delivery status management.
- Ticket status tracking.
- Ticket history to record status changes.
- Comments associated with tickets.
- Users can only access their own tickets.
- Protected routes and CSRF protection.

## Technologies Used

- **Backend:** Python, Flask
- **Database:** PostgreSQL (Neon) and SQLite for local development
- **ORM:** Flask-SQLAlchemy
- **Authentication:** Flask-Login
- **Security:** Flask-WTF (CSRF Protection)
- **Testing:** Pytest
- **Deployment:** Vercel
- **Database Hosting:** Neon
- **Version Control:** Git & GitHub

## User Roles

| Role | Permissions |
|---|---|
| Admin | Manage, validate, and reject requests |
| User | Create requests and track personal tickets |
| Supplier | View relevant requests and update delivery status |

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/dounia-dev/it-equipment-request-manager.git
cd it-equipment-request-manager
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows (PowerShell):**

```powershell
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example environment file:

**Windows:**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Edit `.env` and configure your own `SECRET_KEY`.

For local development, leave `DATABASE_URL` empty to use SQLite.

Set `FLASK_DEBUG=1` to enable automatic demo-user creation. Demo users are created only when the users table is empty.

Never commit your `.env` file or expose database credentials.

### 5. Run the application

```bash
flask run
```

## Local Demo Accounts

When running locally with `FLASK_DEBUG=1` and an empty users table, the application automatically creates:

| Matricule | Role |
|---|---|
| U001 | USER |
| A001 | ADMIN |
| S001 | SUPPLIER |

These accounts are intended for local testing only.

## Testing

Run the automated tests using:

```bash
pytest -v
```

## Live Demo

[Open the deployed application](https://it-equipment-request-manager-zeta.vercel.app)
### Demo Login Credentials

Use the following accounts to test the live application:

| Role | Matricule | Password |
|---|---|---|
| Admin | A001 | admin123 |
| User | U001 | users123 |
| Supplier | S001 | supplier123 |
| User | U002 | users456 |

Each account provides access to different features according to its role.

**Note:** These are public demo accounts intended exclusively for testing the application. Do not use them for real or sensitive data.

## Developer

**Developed as a practical project to demonstrate web development, database management, authentication, access control, and automated testing skills.**