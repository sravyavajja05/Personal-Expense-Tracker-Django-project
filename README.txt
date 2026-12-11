PERSONAL EXPENSE TRACKER - DJANGO PROJECT

PROJECT TYPE
A simple personal expense recording and tracking application.

TECHNOLOGY
- Python
- Django
- SQLite
- Django ORM
- Django's built-in Admin interface

No separately written HTML, CSS, JavaScript, or frontend framework is used.
The application is managed through Django Admin.

SETUP
1. Install Python 3.10 or later.
2. Extract this project ZIP.
3. Open a terminal in the extracted personal_expense_tracker folder.
4. Create and activate a virtual environment:

   python -m venv venv

   Windows:
   venv\Scripts\activate

   macOS/Linux:
   source venv/bin/activate

5. Install Django:

   pip install -r requirements.txt

6. Create the database tables:

   python manage.py migrate

7. Create an administrator account:

   python manage.py createsuperuser

8. Start the server:

   python manage.py runserver

9. Open this address in your browser:

   http://127.0.0.1:8000/admin/

10. Sign in with the superuser account created in step 7.
    Use the Expenses section to add, edit, search, filter, and delete expenses.

OPTIONAL
Run the automated checks:
   python manage.py check

RENDER DEPLOYMENT
1. Connect this GitHub repository to Render and create a Blueprint from
   render.yaml. It creates a free web service and PostgreSQL database.
2. After the first deploy, create an administrator from the Render Shell:
   python manage.py createsuperuser
3. Open /admin/ on the service URL and sign in with that account.

The free PostgreSQL database expires after its free period; export any data
you need to keep before it expires. Render free web services may sleep when
idle.

PROJECT STRUCTURE
expense_tracker/       Django project configuration
expenses/              Expense application
manage.py              Django command-line entry point
requirements.txt       Python dependency
PROJECT_REPORT.txt     Institute project report

NOTE
The local SQLite database file is excluded from source control and is created
when you run migrations. For production, set DJANGO_SECRET_KEY and
DJANGO_DEBUG=0 in the environment.
