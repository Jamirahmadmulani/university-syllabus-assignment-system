from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


# ─── UNIVERSITY ───────────────────────────────────────────────
class University(db.Model):
    __tablename__ = "universities"

    id            = db.Column(db.Integer, primary_key=True)
    name          = db.Column(db.String(200), nullable=False)
    state         = db.Column(db.String(100), default="Maharashtra")
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)

    colleges      = db.relationship("College", backref="university", lazy=True)


# ─── COLLEGE ──────────────────────────────────────────────────
class College(db.Model):
    __tablename__ = "colleges"

    id            = db.Column(db.Integer, primary_key=True)
    name          = db.Column(db.String(300), nullable=False)
    location      = db.Column(db.String(200))
    university_id = db.Column(db.Integer, db.ForeignKey("universities.id"), nullable=False)

    # many-to-many with Course via CollegeCourse
    college_courses = db.relationship("CollegeCourse", backref="college", lazy=True)


# ─── COURSE (GLOBAL / COMMON) ─────────────────────────────────
class Course(db.Model):
    __tablename__ = "courses"

    id       = db.Column(db.Integer, primary_key=True)
    name     = db.Column(db.String(200), nullable=False, unique=True)
    duration = db.Column(db.String(50))          # e.g. "3 Years", "4 Years"

    college_courses = db.relationship("CollegeCourse", backref="course", lazy=True)
    years           = db.relationship("Year", backref="course", lazy=True)


# ─── COLLEGE ↔ COURSE MAPPING ────────────────────────────────
class CollegeCourse(db.Model):
    __tablename__ = "college_courses"

    id         = db.Column(db.Integer, primary_key=True)
    college_id = db.Column(db.Integer, db.ForeignKey("colleges.id"), nullable=False)
    course_id  = db.Column(db.Integer, db.ForeignKey("courses.id"), nullable=False)

    __table_args__ = (db.UniqueConstraint("college_id", "course_id"),)


# ─── YEAR ─────────────────────────────────────────────────────
class Year(db.Model):
    __tablename__ = "years"

    id        = db.Column(db.Integer, primary_key=True)
    year_name = db.Column(db.String(50), nullable=False)   # "First Year", "Second Year"
    course_id = db.Column(db.Integer, db.ForeignKey("courses.id"), nullable=False)

    semesters = db.relationship("Semester", backref="year", lazy=True)


# ─── SEMESTER ─────────────────────────────────────────────────
class Semester(db.Model):
    __tablename__ = "semesters"

    id          = db.Column(db.Integer, primary_key=True)
    semester_no = db.Column(db.Integer, nullable=False)
    year_id     = db.Column(db.Integer, db.ForeignKey("years.id"), nullable=False)

    subjects    = db.relationship("Subject", backref="semester", lazy=True)


# ─── SUBJECT ──────────────────────────────────────────────────
class Subject(db.Model):
    __tablename__ = "subjects"

    id           = db.Column(db.Integer, primary_key=True)
    name         = db.Column(db.String(200), nullable=False)
    subject_code = db.Column(db.String(50))
    semester_id  = db.Column(db.Integer, db.ForeignKey("semesters.id"), nullable=False)

    resources    = db.relationship("Resource", backref="subject", lazy=True)


# ─── RESOURCE (metadata) ──────────────────────────────────────
class Resource(db.Model):
    __tablename__ = "resources"

    id            = db.Column(db.Integer, primary_key=True)
    subject_id    = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable=False)
    title         = db.Column(db.String(255), nullable=False)
    description   = db.Column(db.Text)
    resource_type = db.Column(db.String(50))   # Syllabus / Notes / Assignment / Paper
    uploaded_by   = db.Column(db.Integer, db.ForeignKey("users.id"))
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)

    files         = db.relationship("ResourceFile", backref="resource", lazy=True)


# ─── RESOURCE FILE (actual files) ─────────────────────────────
class ResourceFile(db.Model):
    __tablename__ = "resource_files"

    id          = db.Column(db.Integer, primary_key=True)
    resource_id = db.Column(db.Integer, db.ForeignKey("resources.id"), nullable=False)
    file_name   = db.Column(db.String(255))
    file_path   = db.Column(db.String(255))
    file_type   = db.Column(db.String(50))
    file_size   = db.Column(db.Integer)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)


# ─── USER ─────────────────────────────────────────────────────
class User(db.Model):
    __tablename__ = "users"

    id         = db.Column(db.Integer, primary_key=True)
    name       = db.Column(db.String(150), nullable=False)
    email      = db.Column(db.String(150), unique=True, nullable=False)
    password   = db.Column(db.String(255), nullable=False)
    role       = db.Column(db.String(20), default="student")   # admin / student
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    resources  = db.relationship("Resource", backref="uploader", lazy=True)
