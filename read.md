Job Portal (Django Project)

A simple Job Portal web application built with Django.
It allows users to register, log in, log out, and browse job listings.
Admins can manage job posts through the Django admin panel.

✨ Features

User registration and login system (using Django’s auth)

Job listing page (displays all available jobs)

Job detail page

Admin panel for managing jobs and users

Authentication (only logged-in users can see certain pages)

Responsive HTML templates

📂 Project Structure
jobportalninash/
│── jobportalninash/       # Main project folder
│   ├── settings.py
│   ├── urls.py
│── accounts/              # Handles user authentication
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/accounts/
│── jobs/                  # Handles job listings
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/jobs/
│── templates/             # Shared templates (base.html, etc.)
│── manage.py

🚀 Getting Started
1. Clone the repository
git clone https://github.com/yourusername/jobportalninash.git
cd jobportalninash

2. Create a virtual environment
python -m venv .venv
.venv\Scripts\activate    # Windows

3. Install dependencies
pip install -r requirements.txt



4. Run migrations
python manage.py makemigrations
python manage.py migrate

5. Create a superuser
python manage.py createsuperuser

6. Run the server
python manage.py runserver
if not work use localhost 7000 instead

Now open http://127.0.0.1:8000/ 

🖥️ Usage

Visit /accounts/register/ to create an account

Visit /accounts/login/ to log in

Visit /jobs/ to browse jobs

Visit /admin/ to add/edit job posts