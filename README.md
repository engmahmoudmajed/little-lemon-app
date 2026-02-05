# Little Lemon Restaurant API

> **Meta Back-End Developer Capstone Project**  
> A Django REST Framework API for managing restaurant bookings and menu items for Little Lemon restaurant.

---

## 📝 For Peer Reviewers

### API Endpoints to Test

Please test the following API endpoints using Insomnia or Postman:

#### 1. User Registration & Authentication

```
POST /auth/users/              # Register a new user
POST /auth/token/login/        # Login and get auth token
POST /auth/token/logout/       # Logout
```

#### 2. Menu Items API (No Authentication Required)

```
GET    /api/menu/items         # Get all menu items
POST   /api/menu/items         # Create a menu item
GET    /api/menu/items/{id}    # Get single menu item
PUT    /api/menu/items/{id}    # Update menu item
PATCH  /api/menu/items/{id}    # Partial update menu item
DELETE /api/menu/items/{id}    # Delete menu item
```

#### 3. Table Bookings API (Authentication Required)

```
GET    /api/booking/tables/       # Get all bookings
POST   /api/booking/tables/       # Create a booking
GET    /api/booking/tables/{id}/  # Get single booking
PUT    /api/booking/tables/{id}/  # Update booking
PATCH  /api/booking/tables/{id}/  # Partial update booking
DELETE /api/booking/tables/{id}/  # Delete booking
```

#### 4. Admin Panel

```
/admin/                        # Django admin interface
Username: admin
Password: admin123
```

### Testing Instructions

1. **Start the server**: `python manage.py runserver`
2. **Register a user**: POST to `/auth/users/` with username and password
3. **Get auth token**: POST to `/auth/token/login/` with credentials
4. **Test authenticated endpoints**: Add header `Authorization: Token <your-token>`
5. **Run unit tests**: `python manage.py test restaurant`

---

## 🚀 Features

- **Menu Management**: Create, read, update, and delete menu items
- **Booking System**: Manage table reservations with authentication
- **User Authentication**: Token-based authentication using Djoser
- **REST API**: RESTful endpoints for all resources
- **Admin Interface**: Django admin panel for easy management

## 📋 Prerequisites

- Python 3.14
- pipenv

## 🔧 Installation

1. **Clone the repository**

   ```bash
   cd /path/to/little-lemon-project
   ```

2. **Install dependencies**

   ```bash
   pipenv install
   ```

3. **Activate virtual environment**

   ```bash
   pipenv shell
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional)**

   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000/`

## 📦 Project Structure

```
little-lemon-project/
├── config/               # Project configuration
│   ├── settings.py      # Django settings
│   ├── urls.py          # Main URL configuration
│   └── wsgi.py          # WSGI configuration
├── restaurant/          # Main app
│   ├── models.py        # Data models (Booking, MenuItem)
│   ├── views.py         # API views
│   ├── serializers.py   # DRF serializers
│   ├── urls.py          # App URL patterns
│   └── migrations/      # Database migrations
├── templates/           # HTML templates
├── Pipfile             # Python dependencies
└── manage.py           # Django management script
```

## 🗄️ Data Models

### Booking

- `name`: CharField (max 255 characters)
- `no_of_guests`: IntegerField
- `booking_date`: DateField

### MenuItem

- `dish`: CharField (max 50 characters)
- `price`: DecimalField (5 digits, 2 decimal places)
- `inventory`: IntegerField

## 🔗 API Endpoints

### Menu Items

| Method | Endpoint               | Description                   | Authentication |
| ------ | ---------------------- | ----------------------------- | -------------- |
| GET    | `/api/menu/items`      | List all menu items           | No             |
| POST   | `/api/menu/items`      | Create a new menu item        | No             |
| GET    | `/api/menu/items/<id>` | Retrieve a specific menu item | No             |
| PUT    | `/api/menu/items/<id>` | Update a menu item            | No             |
| DELETE | `/api/menu/items/<id>` | Delete a menu item            | No             |

### Bookings (Table Reservations)

| Method | Endpoint                    | Description                 | Authentication |
| ------ | --------------------------- | --------------------------- | -------------- |
| GET    | `/api/booking/tables/`      | List all bookings           | Required       |
| POST   | `/api/booking/tables/`      | Create a new booking        | Required       |
| GET    | `/api/booking/tables/<id>/` | Retrieve a specific booking | Required       |
| PUT    | `/api/booking/tables/<id>/` | Update a booking            | Required       |
| DELETE | `/api/booking/tables/<id>/` | Delete a booking            | Required       |

### Authentication

| Method | Endpoint              | Description                      |
| ------ | --------------------- | -------------------------------- |
| POST   | `/auth/users/`        | Register a new user              |
| POST   | `/auth/token/login/`  | Login and get token              |
| POST   | `/auth/token/logout/` | Logout                           |
| POST   | `/api-token-auth`     | Alternative token authentication |

## 🔐 Authentication

This API uses token-based authentication. To access protected endpoints:

1. **Register a user**:

   ```bash
   curl -X POST http://127.0.0.1:8000/auth/users/ \
     -H "Content-Type: application/json" \
     -d '{"username":"testuser","password":"testpass123"}'
   ```

2. **Get authentication token**:

   ```bash
   curl -X POST http://127.0.0.1:8000/auth/token/login/ \
     -H "Content-Type: application/json" \
     -d '{"username":"testuser","password":"testpass123"}'
   ```

3. **Use token in requests**:
   ```bash
   curl -X GET http://127.0.0.1:8000/api/booking/tables/ \
     -H "Authorization: Token <your-token-here>"
   ```

## 📝 Example API Usage

### Create a Menu Item

```bash
curl -X POST http://127.0.0.1:8000/api/menu/items \
  -H "Content-Type: application/json" \
  -d '{
    "dish": "Pasta Carbonara",
    "price": "12.99",
    "inventory": 25
  }'
```

### Create a Booking (Authenticated)

```bash
curl -X POST http://127.0.0.1:8000/api/booking/tables/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token <your-token>" \
  -d '{
    "name": "John Doe",
    "no_of_guests": 4,
    "booking_date": "2026-02-10"
  }'
```

### Get All Menu Items

```bash
curl -X GET http://127.0.0.1:8000/api/menu/items
```

````

## ✅ Testing

### Running Unit Tests

The project includes comprehensive unit tests covering:
- Model creation and methods
- All API endpoints (GET, POST, PUT, PATCH, DELETE)
- Authentication and authorization
- User registration and login

**Run all tests:**
```bash
python manage.py test restaurant
````

**Run tests with verbose output:**

```bash
python manage.py test restaurant -v 2
```

**Test Coverage:**

- ✅ 19 unit tests
- ✅ MenuItem model tests
- ✅ Booking model tests
- ✅ Menu API endpoints (all HTTP methods)
- ✅ Booking API endpoints with authentication
- ✅ User authentication (registration & login)

### API Testing with Insomnia/Postman

You can test the API using Insomnia or Postman:

1. **Import the endpoints** from the API Endpoints section
2. **For authenticated endpoints**, first register a user and get a token:
   - POST to `/auth/token/login/` with username and password
   - Copy the `auth_token` from the response
   - Add header: `Authorization: Token <your-token>`

## 🗂️ Version Control

This project uses Git for version control.

**Initialize repository:**

```bash
git init
git add .
git commit -m "Initial commit"
```

**Check status:**

```bash
git status
git log
```

## 🛠️ Technologies Used

- **Django 6.0**: Web framework
- **Django REST Framework**: API toolkit
- **Djoser**: Authentication endpoints
- **SQLite**: Database (default)
- **Pipenv**: Dependency management

## 👥 Admin Panel

Access the Django admin panel at `http://127.0.0.1:8000/admin/`

**Default Admin Credentials:**

- **Username:** `admin`
- **Password:** `admin123`
- **Email:** `admin@littlelemon.com`

> **Note:** These are development credentials. For production, create a strong password using `python manage.py createsuperuser`

## 📄 License

This project is for educational purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For issues or questions, please open an issue in the repository.
