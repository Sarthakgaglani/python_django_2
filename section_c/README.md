# Section C – Doctor Finder REST API (Mini Project)

A robust, production-ready API for managing medical professional data
with advanced querying and data safety.

## Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations
python manage.py makemigrations
python manage.py migrate

# 3. Create superuser (optional, for admin panel)
python manage.py createsuperuser

# 4. Start server
python manage.py runserver
```

## All API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/doctors/` | List all doctors (paginated + ordered) |
| POST | `/api/doctors/` | Create a doctor (201 Created, atomic) |
| GET | `/api/doctors/{id}/` | Get single doctor |
| PUT | `/api/doctors/{id}/` | Full update (atomic) |
| PATCH | `/api/doctors/{id}/` | Partial update (atomic) |
| DELETE | `/api/doctors/{id}/` | Delete doctor (atomic) |
| GET | `/api/doctors/by_city/` | Filter doctors by city |
| GET | `/api/doctors/stats/` | Summary statistics |

## Query Parameters (Pagination & Ordering)

```
?limit=10&offset=0          → first 10 records
?limit=5&offset=10          → records 11-15
?ordering=name              → sort A→Z by name
?ordering=-specialization   → sort Z→A by specialization
?ordering=experience_years  → sort by experience
?search=cardio              → search name/specialization/city
```

## Postman – POST Body (JSON)

```json
{
    "name": "Dr. Anjali Mehta",
    "specialization": "Cardiology",
    "city": "Ahmedabad",
    "experience_years": 10,
    "phone": "9876543210",
    "email": "anjali@example.com"
}
```

Expected: **201 Created**

## API Documentation

Visit `http://127.0.0.1:8000/api/` in your browser to use DRF's **Browsable API**.
This lets you test all endpoints directly without Postman.

## Mini Project Features Covered

| Point | Feature | Implementation |
|-------|---------|----------------|
| 1 | Doctor Profile CRUD | `ModelViewSet` + `DoctorSerializer` |
| 2 | Pagination & Ordering | `LimitOffsetPagination` + `OrderingFilter` |
| 3 | Atomic Transactions | `transaction.atomic()` in perform_create/update/destroy |
| 4 | API Documentation | DRF Browsable API at `/api/` |
