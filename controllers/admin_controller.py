from flask import Blueprint, render_template, request, redirect, url_for, session
from models.models import db, University, College, Course, Year, Semester, Subject, StudyMaterial

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

# -------------------
# LOGIN PAGE
# -------------------
@admin_bp.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == "admin" and password == "admin123":
            session["admin"] = True
            return redirect(url_for("admin.dashboard"))
    return render_template("admin/login.html")


# -------------------
# DASHBOARD
# -------------------
@admin_bp.route("/dashboard")
def dashboard():
    if "admin" not in session:
        return redirect(url_for("admin.login"))

    total_university = University.query.count()
    total_college = College.query.count()
    total_course = Course.query.count()
    total_years = Year.query.count()
    total_semesters = Semester.query.count()
    total_subjects = Subject.query.count()
    total_materials = StudyMaterial.query.count()

    return render_template(
        "admin/dashboard.html",
        total_university=total_university,
        total_college=total_college,
        total_course=total_course,
        total_years=total_years,
        total_semesters=total_semesters,
        total_subjects=total_subjects,
        total_materials=total_materials
    )


# -------------------
# LOGOUT
# -------------------
@admin_bp.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("admin.login"))


# -------------------
# UNIVERSITY CRUD
# -------------------
@admin_bp.route("/university", methods=["GET","POST"])
def manage_university():
    if "admin" not in session:
        return redirect(url_for("admin.login"))
    if request.method == "POST":
        name = request.form.get("name")
        db.session.add(University(name=name))
        db.session.commit()
        return redirect(url_for("admin.manage_university"))
    universities = University.query.all()
    return render_template("admin/university.html", universities=universities)


# -------------------
# COLLEGE CRUD
# -------------------
@admin_bp.route("/college", methods=["GET","POST"])
def manage_college():
    if "admin" not in session:
        return redirect(url_for("admin.login"))
    universities = University.query.all()
    if request.method == "POST":
        name = request.form.get("name")
        university_id = request.form.get("university_id")
        db.session.add(College(name=name, university_id=university_id))
        db.session.commit()
        return redirect(url_for("admin.manage_college"))
    colleges = College.query.all()
    return render_template("admin/college.html", colleges=colleges, universities=universities)


# -------------------
# COURSE CRUD
# -------------------
@admin_bp.route("/course", methods=["GET","POST"])
def manage_course():
    if "admin" not in session:
        return redirect(url_for("admin.login"))
    colleges = College.query.all()
    if request.method == "POST":
        name = request.form.get("name")
        college_id = request.form.get("college_id")
        db.session.add(Course(name=name, college_id=college_id))
        db.session.commit()
        return redirect(url_for("admin.manage_course"))
    courses = Course.query.all()
    return render_template("admin/course.html", courses=courses, colleges=colleges)


# -------------------
# YEAR CRUD
# -------------------
@admin_bp.route("/year", methods=["GET","POST"])
def manage_year():
    if "admin" not in session:
        return redirect(url_for("admin.login"))
    courses = Course.query.all()
    if request.method == "POST":
        year_name = request.form.get("year_name")
        course_id = request.form.get("course_id")
        db.session.add(Year(year_name=year_name, course_id=course_id))
        db.session.commit()
        return redirect(url_for("admin.manage_year"))
    years = Year.query.all()
    return render_template("admin/year.html", years=years, courses=courses)


# -------------------
# SEMESTER CRUD
# -------------------
@admin_bp.route("/semester", methods=["GET","POST"])
def manage_semester():
    if "admin" not in session:
        return redirect(url_for("admin.login"))
    years = Year.query.all()
    if request.method == "POST":
        semester_no = request.form.get("semester_no")
        year_id = request.form.get("year_id")
        db.session.add(Semester(semester_no=semester_no, year_id=year_id))
        db.session.commit()
        return redirect(url_for("admin.manage_semester"))
    semesters = Semester.query.all()
    return render_template("admin/semester.html", semesters=semesters, years=years)


# -------------------
# SUBJECT CRUD
# -------------------
@admin_bp.route("/subject", methods=["GET","POST"])
def manage_subject():
    if "admin" not in session:
        return redirect(url_for("admin.login"))
    semesters = Semester.query.all()
    if request.method == "POST":
        name = request.form.get("name")
        semester_id = request.form.get("semester_id")
        db.session.add(Subject(name=name, semester_id=semester_id))
        db.session.commit()
        return redirect(url_for("admin.manage_subject"))
    subjects = Subject.query.all()
    return render_template("admin/subject.html", subjects=subjects, semesters=semesters)


# -------------------
# STUDY MATERIAL UPLOAD
# -------------------
@admin_bp.route("/material", methods=["GET","POST"])
def manage_material():
    if "admin" not in session:
        return redirect(url_for("admin.login"))
    subjects = Subject.query.all()
    if request.method == "POST":
        subject_id = request.form.get("subject_id")
        title = request.form.get("title")
        material_type = request.form.get("material_type")
        file = request.files.get("file")
        if file:
            file_path = f"static/uploads/{file.filename}"
            file.save(file_path)
            db.session.add(StudyMaterial(
                subject_id=subject_id,
                title=title,
                material_type=material_type,
                file_path=file_path
            ))
            db.session.commit()
        return redirect(url_for("admin.manage_material"))
    materials = StudyMaterial.query.all()
    return render_template("admin/material.html", materials=materials, subjects=subjects)