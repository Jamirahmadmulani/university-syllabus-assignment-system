from flask import Blueprint, render_template, request, jsonify
from models.models import db, University, College, Course, Year, Semester, Subject
from models.models import StudyMaterial

student_bp = Blueprint("student", __name__)


# Home Page
@student_bp.route("/")
def index():
    universities = University.query.all()
    return render_template("index.html", universities=universities)


# -----------------------------
# GET COLLEGES
# -----------------------------
@student_bp.route("/get_colleges", methods=["POST"])
def get_colleges():

    university_id = request.form.get("id")

    colleges = College.query.filter_by(university_id=university_id).all()

    data = []

    for c in colleges:
        data.append({
            "id": c.id,
            "name": c.name
        })

    return jsonify(data)


# -----------------------------
# GET COURSES
# -----------------------------
@student_bp.route("/get_courses", methods=["POST"])
def get_courses():

    college_id = request.form.get("id")

    courses = Course.query.filter_by(college_id=college_id).all()

    data = []

    for c in courses:
        data.append({
            "id": c.id,
            "name": c.name
        })

    return jsonify(data)


# -----------------------------
# GET YEARS
# -----------------------------
@student_bp.route("/get_years", methods=["POST"])
def get_years():

    course_id = request.form.get("id")

    years = Year.query.filter_by(course_id=course_id).all()

    data = []

    for y in years:
        data.append({
            "id": y.id,
            "name": y.year_name
        })

    return jsonify(data)


# -----------------------------
# GET SEMESTERS
# -----------------------------
@student_bp.route("/get_semesters", methods=["POST"])
def get_semesters():

    year_id = request.form.get("id")

    semesters = Semester.query.filter_by(year_id=year_id).all()

    data = []

    for s in semesters:
        data.append({
            "id": s.id,
            "name": "Semester " + str(s.semester_no)
        })

    return jsonify(data)


# -----------------------------
# GET SUBJECTS
# -----------------------------
@student_bp.route("/get_subjects", methods=["POST"])
def get_subjects():

    semester_id = request.form.get("id")

    subjects = Subject.query.filter_by(semester_id=semester_id).all()

    data = []

    for s in subjects:
        data.append({
            "id": s.id,
            "name": s.name
        })

    return jsonify(data)

# -----------------------------
# GET STUDY MATERIALS
# -----------------------------



@student_bp.route("/get_materials", methods=["POST"])
def get_materials():

    subject_id = request.form.get("subject_id")

    materials = StudyMaterial.query.filter_by(subject_id=subject_id).all()

    data = []

    for m in materials:
        data.append({
            "title": m.title,
            "file": m.file_path
        })

    return jsonify(data)