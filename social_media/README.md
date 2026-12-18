# Circle — Django Mini Social Platform

## Features
- User signup, login and logout
- Public feed and user profile pages
- Create text posts
- Like / unlike posts
- Comment on posts
- Follow / unfollow users
- Edit profile bio
- SQLite database and Django admin

## Setup (Windows / VS Code)
1. Install Python 3.10 or newer.
2. Open this folder in VS Code and open Terminal.
3. Create a virtual environment: `py -m venv .venv`
4. Activate in PowerShell: `.venv\Scripts\Activate.ps1`
5. Install: `pip install -r requirements.txt`
6. Create tables: `py manage.py makemigrations network` then `py manage.py migrate`
7. Create admin: `py manage.py createsuperuser`
8. Run: `py manage.py runserver`
9. Visit `http://127.0.0.1:8000/` and create a user at `/signup/`.

## Login / logout
The login and logout routes are available at `/accounts/login/` and `/accounts/logout/`.

## Notes
This is a learning/demo project. It does not include private messaging, image uploads, production deployment, or advanced moderation.
