# 🌱 Breathe ESG Platform

A full-stack ESG (Environmental, Social, and Governance) data management platform built using Django REST Framework and React. The platform enables organizations to upload ESG datasets, classify activities into Scope 1, Scope 2, and Scope 3 emissions, review suspicious records, maintain audit trails, and visualize ESG analytics through an interactive dashboard.

---

## Features

### Authentication
- User Registration
- User Login
- JWT Authentication
- Protected Routes
- Secure Logout

### ESG Data Ingestion
- SAP CSV Upload
- Utility CSV Upload
- Travel CSV Upload
- Data Validation
- Data Normalization

### Activity Management
- Scope Classification
  - Scope 1
  - Scope 2
  - Scope 3
- Activity Tracking
- Suspicious Activity Detection

### Review Workflow
- Approve Activities
- Reject Activities
- Review Queue Management

### Audit Logging
- Activity Creation Logs
- Approval Logs
- Rejection Logs
- Complete Audit Timeline

### Analytics Dashboard
- Total Records
- Suspicious Records
- Scope Distribution
- Activity Listing

---

## Tech Stack

### Backend
- Python
- Django
- Django REST Framework
- JWT Authentication
- SQLite

### Frontend
- React
- Vite
- Material UI
- Axios

### Data Processing
- Pandas

---

## Project Structure

backend/
- tenants
- ingestion
- activities
- review
- audit
- users

frontend/
- pages
- components
- layouts
- routes
- api
- utils

---

## Installation

### Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate

python manage.py runserver