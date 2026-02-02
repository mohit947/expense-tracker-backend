# Expense Tracker – Backend (Django + DRF)

This is the backend service for the Expense Tracker application.  
It provides REST APIs for managing expenses, generating reports, and integrating with a third-party currency conversion API.

## Tech Stack
- Python
- Django
- Django REST Framework
- PostgreSQL (Supabase hosted)

## Features
- Full CRUD APIs for Expenses
- Category-wise expense summary API
- Third-party currency conversion API integration
- PostgreSQL database (Supabase)

## Environment Variables (.env.example)
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your_db_password
DB_HOST=db.xxxxx.supabase.co
DB_PORT=5432

## Run Locally
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

## API Endpoints
GET /api/expenses/
POST /api/expenses/
PUT /api/expenses/{id}/
DELETE /api/expenses/{id}/

GET /api/reports/category-summary/
GET /api/utils/convert/?amount=100&from=USD&to=INR

## Deployment
- Database: Supabase PostgreSQL
- Backend can be deployed on AWS EC2 / Render / Railway
