# 📋 To-Do List Web Application

A modern, beautiful web application for managing to-do tasks built with Flask, featuring RESTful APIs, responsive UI, and comprehensive testing.

## ✨ Features

- ✅ **Complete CRUD Operations**: Create, Read, Update, Delete tasks
- 🌐 **RESTful API**: JSON-based endpoints for seamless integration
- 🎨 **Modern UI**: Bootstrap-powered responsive design with gradients and animations
- 📱 **Mobile-Friendly**: Works perfectly on all devices
- 🧪 **Comprehensive Testing**: Pytest coverage for all API endpoints
- 📊 **SQLite Database**: Lightweight, file-based storage
- 🔒 **No ORM**: Raw SQL implementation as required

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd pelocal-todo
   ```

2. **Set up virtual environment** (outside project folder)
   ```bash
   python -m venv ../venv_pelocal
   ```

3. **Activate virtual environment**
   - Windows: `call ../venv_pelocal/Scripts/activate.bat`
   - Unix/Mac: `source ../venv_pelocal/bin/activate`

4. **Install dependencies**
   ```bash
   pip install flask pytest
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   ```
   http://127.0.0.1:5000/
   ```

## 📖 API Documentation

### Endpoints Overview

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks` | Retrieve all tasks |
| POST | `/api/tasks` | Create a new task |
| GET | `/api/tasks/{id}` | Get a specific task |
| PUT | `/api/tasks/{id}` | Update a task |
| DELETE | `/api/tasks/{id}` | Delete a task |

### Detailed API Reference

#### GET /api/tasks
Retrieve all tasks.

**Response:**
```json
[
  {
    "id": 1,
    "title": "Task Title",
    "description": "Task Description",
    "due_date": "2023-12-31",
    "status": "pending"
  }
]
```

#### POST /api/tasks
Create a new task.

**Request Body:**
```json
{
  "title": "Task Title",
  "description": "Task Description",
  "due_date": "2023-12-31",
  "status": "pending"
}
```

**Response:**
```json
{
  "id": 1,
  "message": "Task created"
}
```

#### GET /api/tasks/{id}
Retrieve a specific task by ID.

**Response:**
```json
{
  "id": 1,
  "title": "Task Title",
  "description": "Task Description",
  "due_date": "2023-12-31",
  "status": "pending"
}
```

#### PUT /api/tasks/{id}
Update a task.

**Request Body:**
```json
{
  "title": "Updated Title",
  "status": "completed"
}
```

**Response:**
```json
{
  "message": "Task updated"
}
```

#### DELETE /api/tasks/{id}
Delete a task.

**Response:**
```json
{
  "message": "Task deleted"
}
```

## 🧪 Running Tests

```bash
# Activate virtual environment
call ../venv_pelocal/Scripts/activate.bat

# Run tests
pytest
```

## 🗄️ Database Schema

```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    due_date TEXT,
    status TEXT DEFAULT 'pending'
);
```

## 🏗️ Project Structure

```
pelocal-todo/
├── app.py                 # Main Flask application
├── models.py              # Task model with database operations
├── templates/
│   ├── index.html         # Task list page
│   └── add.html           # Add task page
├── tests/
│   └── test_app.py        # API tests
├── static/                # Static files (CSS/JS)
├── README.md              # This file
├── .gitignore            # Git ignore rules
└── tasks.db              # SQLite database (auto-generated)
```

## 🎯 Key Features

- **No ORM**: Direct SQL queries for database operations
- **RESTful Design**: Proper HTTP methods and status codes
- **Error Handling**: Comprehensive exception handling with logging
- **Modern UI**: Bootstrap 5 with custom styling
- **AJAX Integration**: Seamless frontend-backend communication
- **Validation**: Input validation on both client and server
- **Responsive**: Mobile-first design approach

## 🔧 Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Testing**: pytest
- **Icons**: Font Awesome

## 📝 Notes

- Basic error handling and logging are implemented using Flask's logging capabilities.
- Templates are integrated with API endpoints using JavaScript AJAX calls.
- The application uses raw SQL queries without any ORM as specified.
- Virtual environment is set up outside the project folder for better organization.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `pytest`
5. Submit a pull request

## 📄 License

This project is for educational purposes. Feel free to use and modify as needed.