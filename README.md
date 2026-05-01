# Notes API - Django REST Framework

A simple RESTful API for a Notes application built with Django and Django REST Framework. This API provides full CRUD (Create, Read, Update, Delete) operations for managing notes with in-memory storage.

## Features

- **RESTful API Design**: Follows REST principles for clean and predictable endpoints
- **In-Memory Storage**: Notes are stored in memory without database persistence
- **CRUD Operations**: Complete Create, Read, Update, Delete functionality
- **Input Validation**: Validates that at least title or content is provided
- **Professional Structure**: Follows Django best practices with proper separation of concerns
- **Browsable API**: Django REST Framework's built-in API browser for easy testing

## Project Structure

```
oxlab/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── notes_api/              # Project configuration
│   ├── __init__.py
│   ├── settings.py         # Django settings
│   ├── urls.py             # Root URL configuration
│   └── wsgi.py             # WSGI configuration
├── notes/                  # Notes app
│   ├── __init__.py
│   ├── apps.py             # App configuration
│   ├── models.py           # In-memory Note model
│   ├── serializers.py      # Data serializers
│   ├── views.py            # API views
│   ├── urls.py             # App URL routing
│   └── admin.py            # Admin configuration
└── templates/              # HTML templates (optional)
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Clone or navigate to the project directory**

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the development server**
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000/`

## API Endpoints

### Base URL
```
http://127.0.0.1:8000/
```

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/notes/` | Create a new note |
| GET | `/notes/` | Retrieve all notes |
| GET | `/notes/:id/` | Retrieve a specific note by ID |
| PUT | `/notes/:id/` | Update a note by ID |
| DELETE | `/notes/:id/` | Delete a note by ID |

## API Usage Examples

### Create a Note

**Request:**
```bash
curl -X POST http://127.0.0.1:8000/notes/ \
  -H "Content-Type: application/json" \
  -d '{"title": "My First Note", "content": "This is the content of my note"}'
```

**Response (201 Created):**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "My First Note",
    "content": "This is the content of my note",
    "created_at": "2026-05-01T09:30:00.000000",
    "updated_at": "2026-05-01T09:30:00.000000"
  }
}
```

### Get All Notes

**Request:**
```bash
curl http://127.0.0.1:8000/notes/
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "title": "My First Note",
      "content": "This is the content of my note",
      "created_at": "2026-05-01T09:30:00.000000",
      "updated_at": "2026-05-01T09:30:00.000000"
    }
  ],
  "count": 1
}
```

### Get a Specific Note

**Request:**
```bash
curl http://127.0.0.1:8000/notes/1/
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "My First Note",
    "content": "This is the content of my note",
    "created_at": "2026-05-01T09:30:00.000000",
    "updated_at": "2026-05-01T09:30:00.000000"
  }
}
```

### Update a Note

**Request:**
```bash
curl -X PUT http://127.0.0.1:8000/notes/1/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Title", "content": "Updated content"}'
```

**Response (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Updated Title",
    "content": "Updated content",
    "created_at": "2026-05-01T09:30:00.000000",
    "updated_at": "2026-05-01T09:35:00.000000"
  }
}
```

### Delete a Note

**Request:**
```bash
curl -X DELETE http://127.0.0.1:8000/notes/1/
```

**Response (200 OK):**
```json
{
  "success": true,
  "message": "Note deleted successfully"
}
```

## Error Responses

### 400 Bad Request
```json
{
  "success": false,
  "error": "At least one of title or content is required."
}
```

### 404 Not Found
```json
{
  "success": false,
  "error": "Note not found"
}
```

### 500 Internal Server Error
```json
{
  "success": false,
  "error": "Internal server error"
}
```

## Testing the API

### Using the Browsable API

Django REST Framework provides a built-in browsable API interface. Simply navigate to:

- `http://127.0.0.1:8000/notes/` - View and interact with all notes
- `http://127.0.0.1:8000/notes/1/` - View and interact with a specific note

### Using cURL

See the API usage examples above for cURL commands.

### Using Python requests

```python
import requests

BASE_URL = "http://127.0.0.1:8000"

# Create a note
response = requests.post(f"{BASE_URL}/notes/", json={
    "title": "Test Note",
    "content": "Test content"
})
print(response.json())

# Get all notes
response = requests.get(f"{BASE_URL}/notes/")
print(response.json())

# Get specific note
response = requests.get(f"{BASE_URL}/notes/1/")
print(response.json())

# Update note
response = requests.put(f"{BASE_URL}/notes/1/", json={
    "title": "Updated",
    "content": "Updated content"
})
print(response.json())

# Delete note
response = requests.delete(f"{BASE_URL}/notes/1/")
print(response.json())
```

## Data Model

### Note Object

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Unique identifier (auto-incremented) |
| title | String | Note title (optional) |
| content | String | Note content (optional) |
| created_at | DateTime | ISO 8601 timestamp of creation |
| updated_at | DateTime | ISO 8601 timestamp of last update |

**Note:** At least one of `title` or `content` must be provided when creating or updating a note.

## Important Notes

- **In-Memory Storage**: All notes are stored in memory. Data will be lost when the server restarts.
- **No Database**: This implementation does not use a database. For production use, consider using Django models with a proper database backend.
- **Single Instance**: The in-memory storage is not shared across multiple server instances.
- **Thread Safety**: The current implementation uses a class-level dictionary which is not thread-safe. For production use, consider adding proper locking mechanisms.

## Development

### Running Tests

To run tests (if test cases are added):
```bash
python manage.py test
```

### Code Structure

- **models.py**: Contains the `NoteManager` class with in-memory storage operations
- **serializers.py**: Django REST Framework serializers for data validation and serialization
- **views.py**: `NoteViewSet` class implementing CRUD operations
- **urls.py**: URL routing configuration using Django REST Framework's router

## License

ISC

## Author

Backend Developer Test Project
