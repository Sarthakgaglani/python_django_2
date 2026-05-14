# Section B – Doctor Finder API (Django REST Framework)

## Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations
python manage.py makemigrations
python manage.py migrate

# 3. Create superuser (optional)
python manage.py createsuperuser

# 4. Start server
python manage.py runserver
```

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/doctors/` | List all doctors (paginated) |
| POST | `/api/doctors/` | Create a doctor (returns 201) |
| GET | `/api/doctors/{id}/` | Get single doctor |
| PUT | `/api/doctors/{id}/` | Update doctor |
| PATCH | `/api/doctors/{id}/` | Partial update |
| DELETE | `/api/doctors/{id}/` | Delete doctor |

## Query Parameters

- `?page=2` → go to page 2
- `?page_size=10` → 10 records per page
- `?search=cardio` → search by name/specialization/city
- `?ordering=name` → sort ascending by name
- `?ordering=-name` → sort descending by name

## Postman – POST Body (JSON)

```json
{
    "name": "Dr. Anjali Mehta",
    "specialization": "Cardiology",
    "city": "Ahmedabad"
}
```

Expected: **201 Created**

## Tasks Covered

- **Task 1** – Doctor model with name, specialization, city
- **Task 2** – ModelViewSet + DefaultRouter for auto CRUD endpoints
- **Task 3** – PageNumberPagination (page_size=5)
- **Task 4** – perform_create overridden with transaction.atomic()
- **Task 5** – Test via Postman as described above
