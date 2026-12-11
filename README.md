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

- **Database:** PostgreSQL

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

| Admin | Manage and validate requests |

| User | Create requests and track personal tickets |

| Supplier | View assigned requests and update delivery status |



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



**Windows:**

```powershell

venvScriptsactivate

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



Create a `.env` file in the project root:



```env

DATABASE_URL=your_database_url

SECRET_KEY=your_secret_key

```



Never commit your `.env` file or expose database credentials.



### 5. Run the application



```bash

flask run

```



## Testing



Run the automated tests using:



```bash

pytest -v

```



## Live Demo



[Open the deployed application](https://it-equipment-request-manager-zeta.vercel.app)



## Developer



**Developed as a practical project to demonstrate web development, database management, authentication, access control, and automated testing skills.**

