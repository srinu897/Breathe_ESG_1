# Architecture Decisions

## Backend

Chosen:
- Django
- Django REST Framework

Reason:
- Fast API development
- Built-in admin panel
- ORM support
- Rapid prototyping

---

## Frontend

Chosen:
- React
- Vite
- Material UI

Reason:
- Component-based design
- Fast development experience
- Professional UI components

---

## Database

Chosen:
- SQLite

Reason:
- Lightweight
- Suitable for assignment/demo environment

---

## File Processing

Chosen:
- Pandas

Reason:
- Easy CSV parsing
- Efficient data transformation

---

## Review Workflow

All uploaded records create:
- ActivityRecord
- Review
- AuditLog

Reason:
- Complete auditability
- Human validation support