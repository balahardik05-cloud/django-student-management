# 🎓 Student Management System

A full-stack CRUD web application built with **Python, Django and MySQL** to manage student records — add, view, edit, delete and search students, with a login-protected dashboard showing live counts by course and status.

![Dashboard screenshot placeholder](docs/dashboard.png)
<!-- TODO: replace docs/dashboard.png with a real screenshot of the dashboard. -->

## ✨ Features

- **Authentication** — login/logout using Django's built-in auth; every page requires sign-in
- **Dashboard** — total / active / inactive student counts, number of courses, students-by-course table, recently added students
- **Student CRUD** — create, read (list + detail), update and delete student records with a confirmation page before deleting
- **Search & filter** — search by name, email, phone or course; filter the list by course
- **Form validation** — unique email, phone number validation, required fields with inline error messages
- **Flash messages** — success feedback after add / edit / delete
- **Django Admin** — students registered in the admin with search, filters and list display
- **Responsive UI** — clean custom CSS (no framework), works on mobile and desktop
- **MySQL-ready** — database configured through environment variables, with an automatic SQLite fallback for a quick local demo

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.12, Django 5 |
| Database | MySQL 8 (via PyMySQL) — SQLite fallback for demo |
| Frontend | HTML5, CSS3, JavaScript (Django templates) |
| Tools | Git, GitHub, VS Code |

## 🚀 Getting Started

### 1. Clone and install

```bash
git clone https://github.com/balahardik05-cloud/django-student-management.git
cd django-student-management

python -m venv venv
# Windows: venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

`requirements.txt` installs **Django** and **PyMySQL** (a pure-Python MySQL driver, so no C compiler is needed; the project registers it as `MySQLdb` in `config/__init__.py`). If you prefer the official driver, uncomment `mysqlclient` in `requirements.txt` instead.

### 2. Option A — Run with MySQL (recommended)

Create the database in MySQL:

```sql
CREATE DATABASE student_management_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Then set the environment variables (see `.env.example`):

```bash
# macOS / Linux
export DB_ENGINE=mysql
export DB_NAME=student_management_db
export DB_USER=root
export DB_PASSWORD=your_mysql_password
export DB_HOST=localhost
export DB_PORT=3306

# Windows (PowerShell)
$env:DB_ENGINE="mysql"
$env:DB_NAME="student_management_db"
$env:DB_USER="root"
$env:DB_PASSWORD="your_mysql_password"
$env:DB_HOST="localhost"
$env:DB_PORT="3306"
```

### 2. Option B — Run with SQLite (quick demo, no setup)

Skip the environment variables entirely. When `DB_ENGINE` is not set to `mysql`, Django automatically uses a local `db.sqlite3` file.

### 3. Migrate and run

```bash
python manage.py migrate
python manage.py createsuperuser   # create your login account
python manage.py runserver
```

Open <http://127.0.0.1:8000/> and log in with the superuser account. The Django admin is at <http://127.0.0.1:8000/admin/>.

### 4. Run the tests

```bash
python manage.py test
```

## 📁 Project Structure

```
django-student-management/
├── manage.py
├── requirements.txt
├── .env.example
├── config/                  # Project settings, root URLs, WSGI/ASGI
│   ├── settings.py          # MySQL via env vars, SQLite fallback
│   └── urls.py
└── students/                # Main app
    ├── models.py            # Student model
    ├── views.py             # Dashboard + CRUD views (login required)
    ├── forms.py             # StudentForm with validation
    ├── urls.py              # App routes + login/logout
    ├── admin.py             # Admin registration
    ├── tests.py             # CRUD / auth / search tests
    ├── migrations/
    ├── templates/students/  # base, login, dashboard, list, detail, form, delete
    └── static/students/     # style.css
```

## 🔗 URLs

| URL | Page |
|---|---|
| `/` | Dashboard |
| `/students/` | Student list (search + course filter) |
| `/students/add/` | Add student |
| `/students/<id>/` | Student detail |
| `/students/<id>/edit/` | Edit student |
| `/students/<id>/delete/` | Delete confirmation |
| `/login/` · `/logout/` | Authentication |
| `/admin/` | Django admin |

## 👨‍💻 Author

**Balasubramani D** — Full Stack Developer (Python, Django, React.js, MySQL), Villupuram, Tamil Nadu. Open to work in Chennai & Bengaluru.

- 🌐 Portfolio: https://myportfolio-eight-henna-71.vercel.app/
- 💻 GitHub: https://github.com/balahardik05-cloud
- 🔗 LinkedIn: https://www.linkedin.com/in/balasubramani-d-a3768a288/
- 📧 Email: balahardik05@gmail.com
