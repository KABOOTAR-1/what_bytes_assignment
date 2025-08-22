Made by AI

# Healthcare Backend API
A Django REST API backend system for healthcare applications with JWT authentication, patient management, doctor management, and patient-doctor mapping functionality.

## Features

- **JWT Authentication**: Secure user registration and login
- **Patient Management**: Full CRUD operations for patient records
- **Doctor Management**: Complete doctor profile management
- **Patient-Doctor Mapping**: Assign and manage doctor-patient relationships
- **PostgreSQL Database**: Robust data storage
- **RESTful API Design**: Clean and intuitive endpoints

## Tech Stack

- **Backend**: Django 4.2.7, Django REST Framework 3.14.0
- **Database**: PostgreSQL
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Python**: 3.13.7

## Prerequisites

- Python 3.13.7
- PostgreSQL
- pip (Python package manager)

## Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd whatBytes_assignment
```

### 2. Create Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. PostgreSQL Setup

#### Install PostgreSQL
- **Windows**: Download from [postgresql.org](https://www.postgresql.org/download/windows/)
- **macOS**: `brew install postgresql`
- **Linux**: `sudo apt-get install postgresql postgresql-contrib`

#### Create Database
```sql
-- Connect to PostgreSQL as superuser
psql -U postgres

-- Create database
CREATE DATABASE healthcare_db;

-- Create user (optional)
CREATE USER healthcare_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO healthcare_user;

-- Exit PostgreSQL
\q
```

### 5. Environment Configuration

Create a `.env` file in the project root:
```bash
cp .env.example .env
```

Update `.env` with your PostgreSQL credentials:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your-db-password
DB_HOST=localhost
DB_PORT=5432
```

### 6. Database Migration
```bash
python manage.py makemigrations authentication
python manage.py makemigrations patients  
python manage.py makemigrations doctors
python manage.py makemigrations mappings
python manage.py migrate
```

### 7. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 8. Run the Server
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/`

## API Endpoints

### Authentication APIs

#### Register User
- **POST** `/api/auth/register/`
- **Body**:
```json
{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "securepassword123",
    "password_confirm": "securepassword123"
}
```

#### Login User
- **POST** `/api/auth/login/`
- **Body**:
```json
{
    "email": "john@example.com",
    "password": "securepassword123"
}
```

### Patient Management APIs

#### Create Patient
- **POST** `/api/patients/`
- **Headers**: `Authorization: Bearer <access_token>`
- **Body**:
```json
{
    "name": "Jane Smith",
    "age": 30,
    "gender": "F",
    "phone": "+1234567890",
    "email": "jane@example.com",
    "address": "123 Main St, City, State",
    "medical_history": "No known allergies"
}
```

#### Get All Patients
- **GET** `/api/patients/`
- **Headers**: `Authorization: Bearer <access_token>`

#### Get Patient Details
- **GET** `/api/patients/<id>/`
- **Headers**: `Authorization: Bearer <access_token>`

#### Update Patient
- **PUT** `/api/patients/<id>/`
- **Headers**: `Authorization: Bearer <access_token>`
- **Body**: Same as create patient

#### Delete Patient
- **DELETE** `/api/patients/<id>/`
- **Headers**: `Authorization: Bearer <access_token>`

### Doctor Management APIs

#### Create Doctor
- **POST** `/api/doctors/`
- **Headers**: `Authorization: Bearer <access_token>`
- **Body**:
```json
{
    "name": "Dr. Smith",
    "specialization": "CARDIOLOGY",
    "phone": "+1234567890",
    "email": "dr.smith@hospital.com",
    "experience_years": 10,
    "qualification": "MBBS, MD Cardiology",
    "hospital_clinic": "City Hospital",
    "address": "456 Medical Center Dr",
    "consultation_fee": 150.00
}
```

#### Get All Doctors
- **GET** `/api/doctors/`
- **Headers**: `Authorization: Bearer <access_token>`

#### Get Doctor Details
- **GET** `/api/doctors/<id>/`
- **Headers**: `Authorization: Bearer <access_token>`

#### Update Doctor
- **PUT** `/api/doctors/<id>/`
- **Headers**: `Authorization: Bearer <access_token>`
- **Body**: Same as create doctor

#### Delete Doctor
- **DELETE** `/api/doctors/<id>/`
- **Headers**: `Authorization: Bearer <access_token>`

### Patient-Doctor Mapping APIs

#### Assign Doctor to Patient
- **POST** `/api/mappings/`
- **Headers**: `Authorization: Bearer <access_token>`
- **Body**:
```json
{
    "patient_id": 1,
    "doctor_id": 2,
    "notes": "Regular checkup appointment"
}
```

#### Get All Mappings
- **GET** `/api/mappings/`
- **Headers**: `Authorization: Bearer <access_token>`

#### Get Patient's Doctors
- **GET** `/api/mappings/<patient_id>/`
- **Headers**: `Authorization: Bearer <access_token>`

#### Remove Doctor from Patient
- **DELETE** `/api/mappings/<mapping_id>/`
- **Headers**: `Authorization: Bearer <access_token>`

## Doctor Specializations

Available specialization choices:
- `CARDIOLOGY` - Cardiology
- `DERMATOLOGY` - Dermatology
- `NEUROLOGY` - Neurology
- `ORTHOPEDICS` - Orthopedics
- `PEDIATRICS` - Pediatrics
- `PSYCHIATRY` - Psychiatry
- `RADIOLOGY` - Radiology
- `SURGERY` - Surgery
- `GYNECOLOGY` - Gynecology
- `GENERAL` - General Medicine
- `OTHER` - Other

## Patient Gender Choices

- `M` - Male
- `F` - Female
- `O` - Other

## Error Handling

The API returns appropriate HTTP status codes:
- `200` - Success
- `201` - Created
- `400` - Bad Request (validation errors)
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `500` - Internal Server Error

Error responses include detailed messages:
```json
{
    "error": "Error description",
    "details": "Additional error details"
}
```

## Testing the API

### Using Postman

1. **Register a user** using `/api/auth/register/`
2. **Login** using `/api/auth/login/` to get JWT tokens
3. **Add the Bearer token** to Authorization header for protected endpoints
4. **Test all CRUD operations** for patients, doctors, and mappings

### Using curl

```bash
# Register user
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@example.com","password":"securepass123","password_confirm":"securepass123"}'

# Login user
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"john@example.com","password":"securepass123"}'

# Create patient (replace <token> with actual access token)
curl -X POST http://localhost:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <token>" \
  -d '{"name":"Jane Smith","age":30,"gender":"F","phone":"+1234567890","address":"123 Main St"}'
```

## Project Structure

```
healthcare_backend/
├── authentication/          # User authentication app
├── patients/               # Patient management app
├── doctors/                # Doctor management app
├── mappings/               # Patient-doctor mapping app
├── healthcare_backend/     # Main project settings
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore           # Git ignore file
└── README.md           # This file
```

## Security Features

- **JWT Authentication**: Secure token-based authentication
- **Password Validation**: Strong password requirements
- **User-specific Data**: Patients are isolated per user
- **Environment Variables**: Sensitive data stored securely
- **CORS Configuration**: Proper cross-origin resource sharing
