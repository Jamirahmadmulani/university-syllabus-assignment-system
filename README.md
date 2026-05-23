# Career Bridge Project

A Flask-based web application for managing university study materials, syllabi, and assignments across colleges, courses, and semesters.

## Project Structure

```
career_bridge_project/
├── app.py                    # Main Flask app entry point
├── config.py                 # App configuration (DB, uploads, secret key)
├── requirements.txt          # Python dependencies
├── models/
│   └── models.py             # SQLAlchemy database models
├── controllers/
│   ├── student_controller.py # Student-facing routes
│   └── admin_controller.py   # Admin-facing routes
├── templates/                # Jinja2 HTML templates
└── static/
    └── uploads/              # Uploaded study material files
```

## Database Models

The app uses a hierarchical structure:

```
University → College → Course → Year → Semester → Subject → StudyMaterial
```

| Model | Table | Description |
|---|---|---|
| University | universities | Top-level institution |
| College | colleges | Belongs to a university |
| Course | courses | Belongs to a college |
| Year | years | Academic year within a course |
| Semester | semesters | Semester within a year |
| Subject | subjects | Subject within a semester |
| StudyMaterial | study_materials | Files/materials linked to a subject |

## Setup

### Prerequisites

- Python 3.10+
- MySQL running locally

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Database

Create the MySQL database:

```sql
CREATE DATABASE career_bridge;
```

Update `config.py` if your MySQL credentials differ from the default (`root:root`).

### Run

```bash
python app.py
```

The app runs at `http://127.0.0.1:5000` in debug mode.

## Configuration (`config.py`)

| Key | Default | Description |
|---|---|---|
| SQLALCHEMY_DATABASE_URI | `mysql+pymysql://root:root@localhost/career_bridge` | Database connection string |
| UPLOAD_FOLDER | `static/uploads` | Directory for uploaded files |
| SECRET_KEY | `secret123` | Flask session secret (change in production) |

## Blueprints

- **`student_bp`** — routes for students to browse and download materials
- **`admin_bp`** — routes for admins to upload and manage content
