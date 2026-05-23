import os
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.utils import secure_filename
from models.models import db, University, College, CollegeCourse, Course, Year, Semester, Subject, Resource, ResourceFile, User

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

ALLOWED_EXTENSIONS = {"pdf", "doc", "docx", "ppt", "pptx", "jpg", "jpeg", "png", "zip"}


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if "admin" not in session:
            return redirect(url_for("admin.login"))
        return f(*args, **kwargs)
    return decorated


# ─── AUTH ─────────────────────────────────────────────────────
@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email    = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email, role="admin").first()
        if user:
            from werkzeug.security import check_password_hash
            if check_password_hash(user.password, password):
                session["admin"]    = True
                session["admin_id"] = user.id
                return redirect(url_for("admin.dashboard"))
        flash("Invalid email or password.", "danger")
    return render_template("admin/login.html")


@admin_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("admin.login"))


# ─── DASHBOARD ────────────────────────────────────────────────
@admin_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("admin/dashboard.html",
        total_university = University.query.count(),
        total_college    = College.query.count(),
        total_course     = Course.query.count(),
        total_years      = Year.query.count(),
        total_semesters  = Semester.query.count(),
        total_subjects   = Subject.query.count(),
        total_resources  = Resource.query.count(),
    )


# ─── UNIVERSITY ───────────────────────────────────────────────
@admin_bp.route("/university", methods=["GET", "POST"])
@login_required
def manage_university():
    if request.method == "POST":
        name  = request.form.get("name", "").strip()
        state = request.form.get("state", "Maharashtra").strip()
        if name:
            db.session.add(University(name=name, state=state))
            db.session.commit()
            flash("University added.", "success")
        return redirect(url_for("admin.manage_university"))
    universities = University.query.order_by(University.name).all()
    return render_template("admin/university.html", universities=universities)


# ─── COLLEGE ──────────────────────────────────────────────────
@admin_bp.route("/college", methods=["GET", "POST"])
@login_required
def manage_college():
    universities = University.query.order_by(University.name).all()
    if request.method == "POST":
        name          = request.form.get("name", "").strip()
        location      = request.form.get("location", "").strip()
        university_id = request.form.get("university_id")
        if name and university_id:
            db.session.add(College(name=name, location=location, university_id=university_id))
            db.session.commit()
            flash("College added.", "success")
        return redirect(url_for("admin.manage_college"))
    colleges = College.query.order_by(College.name).all()
    return render_template("admin/college.html", colleges=colleges, universities=universities)


# ─── COURSE (global) ──────────────────────────────────────────
@admin_bp.route("/course", methods=["GET", "POST"])
@login_required
def manage_course():
    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        duration = request.form.get("duration", "").strip()
        if name:
            if not Course.query.filter_by(name=name).first():
                db.session.add(Course(name=name, duration=duration))
                db.session.commit()
                flash("Course added.", "success")
            else:
                flash("Course already exists.", "warning")
        return redirect(url_for("admin.manage_course"))
    courses = Course.query.order_by(Course.name).all()
    return render_template("admin/course.html", courses=courses)


# ─── COLLEGE ↔ COURSE MAPPING ────────────────────────────────
@admin_bp.route("/college_course", methods=["GET", "POST"])
@login_required
def manage_college_course():
    colleges = College.query.order_by(College.name).all()
    courses  = Course.query.order_by(Course.name).all()
    if request.method == "POST":
        college_id = request.form.get("college_id")
        course_ids = request.form.getlist("course_ids")
        if college_id:
            # Remove existing, re-add selected
            CollegeCourse.query.filter_by(college_id=college_id).delete()
            for cid in course_ids:
                db.session.add(CollegeCourse(college_id=college_id, course_id=cid))
            db.session.commit()
            flash("College–Course mapping updated.", "success")
        return redirect(url_for("admin.manage_college_course"))
    mappings = CollegeCourse.query.all()
    return render_template("admin/college_course.html",
        colleges=colleges, courses=courses, mappings=mappings)


# ─── YEAR ─────────────────────────────────────────────────────
@admin_bp.route("/year", methods=["GET", "POST"])
@login_required
def manage_year():
    courses = Course.query.order_by(Course.name).all()
    if request.method == "POST":
        year_name = request.form.get("year_name", "").strip()
        course_id = request.form.get("course_id")
        if year_name and course_id:
            db.session.add(Year(year_name=year_name, course_id=course_id))
            db.session.commit()
            flash("Year added.", "success")
        return redirect(url_for("admin.manage_year"))
    years = Year.query.all()
    return render_template("admin/year.html", years=years, courses=courses)


# ─── SEMESTER ─────────────────────────────────────────────────
@admin_bp.route("/semester", methods=["GET", "POST"])
@login_required
def manage_semester():
    years = Year.query.all()
    if request.method == "POST":
        semester_no = request.form.get("semester_no")
        year_id     = request.form.get("year_id")
        if semester_no and year_id:
            db.session.add(Semester(semester_no=semester_no, year_id=year_id))
            db.session.commit()
            flash("Semester added.", "success")
        return redirect(url_for("admin.manage_semester"))
    semesters = Semester.query.all()
    return render_template("admin/semester.html", semesters=semesters, years=years)


# ─── SUBJECT ──────────────────────────────────────────────────
@admin_bp.route("/subject", methods=["GET", "POST"])
@login_required
def manage_subject():
    semesters = Semester.query.all()
    if request.method == "POST":
        name         = request.form.get("name", "").strip()
        subject_code = request.form.get("subject_code", "").strip()
        semester_id  = request.form.get("semester_id")
        if name and semester_id:
            db.session.add(Subject(name=name, subject_code=subject_code, semester_id=semester_id))
            db.session.commit()
            flash("Subject added.", "success")
        return redirect(url_for("admin.manage_subject"))
    subjects = Subject.query.all()
    return render_template("admin/subject.html", subjects=subjects, semesters=semesters)


# ─── RESOURCE UPLOAD ──────────────────────────────────────────
@admin_bp.route("/resource", methods=["GET", "POST"])
@login_required
def manage_resource():
    subjects = Subject.query.order_by(Subject.name).all()
    if request.method == "POST":
        subject_id    = request.form.get("subject_id")
        title         = request.form.get("title", "").strip()
        description   = request.form.get("description", "").strip()
        resource_type = request.form.get("resource_type", "").strip()
        files         = request.files.getlist("files")

        if subject_id and title:
            resource = Resource(
                subject_id    = subject_id,
                title         = title,
                description   = description,
                resource_type = resource_type,
                uploaded_by   = session.get("admin_id"),
            )
            db.session.add(resource)
            db.session.flush()

            from flask import current_app
            upload_folder = current_app.config["UPLOAD_FOLDER"]
            os.makedirs(upload_folder, exist_ok=True)

            for f in files:
                if f and f.filename and allowed_file(f.filename):
                    filename  = secure_filename(f.filename)
                    save_path = os.path.join(upload_folder, filename)
                    f.save(save_path)
                    db.session.add(ResourceFile(
                        resource_id = resource.id,
                        file_name   = filename,
                        file_path   = save_path,
                        file_type   = filename.rsplit(".", 1)[-1].lower(),
                        file_size   = os.path.getsize(save_path),
                    ))

            db.session.commit()
            flash("Resource uploaded successfully.", "success")
        return redirect(url_for("admin.manage_resource"))

    resources = Resource.query.order_by(Resource.created_at.desc()).all()
    return render_template("admin/resource.html", resources=resources, subjects=subjects)


# ─── DELETE / EDIT helpers ────────────────────────────────────

@admin_bp.route("/resource/delete/<int:rid>", methods=["POST"])
@login_required
def delete_resource(rid):
    r = Resource.query.get_or_404(rid)
    for f in r.files:
        if os.path.exists(f.file_path):
            os.remove(f.file_path)
        db.session.delete(f)
    db.session.delete(r)
    db.session.commit()
    flash("Resource deleted.", "info")
    return redirect(url_for("admin.manage_resource"))


# ─── UNIVERSITY EDIT / DELETE ─────────────────────────────────
@admin_bp.route("/university/edit/<int:uid>", methods=["POST"])
@login_required
def edit_university(uid):
    u = University.query.get_or_404(uid)
    u.name  = request.form.get("name", u.name).strip()
    u.state = request.form.get("state", u.state).strip()
    db.session.commit()
    flash("University updated.", "success")
    return redirect(url_for("admin.manage_university"))

@admin_bp.route("/university/delete/<int:uid>", methods=["POST"])
@login_required
def delete_university(uid):
    u = University.query.get_or_404(uid)
    db.session.delete(u)
    db.session.commit()
    flash("University deleted.", "info")
    return redirect(url_for("admin.manage_university"))


# ─── COLLEGE EDIT / DELETE ────────────────────────────────────
@admin_bp.route("/college/edit/<int:cid>", methods=["POST"])
@login_required
def edit_college(cid):
    c = College.query.get_or_404(cid)
    c.name          = request.form.get("name", c.name).strip()
    c.location      = request.form.get("location", c.location or "").strip()
    c.university_id = request.form.get("university_id", c.university_id)
    db.session.commit()
    flash("College updated.", "success")
    return redirect(url_for("admin.manage_college"))

@admin_bp.route("/college/delete/<int:cid>", methods=["POST"])
@login_required
def delete_college(cid):
    c = College.query.get_or_404(cid)
    db.session.delete(c)
    db.session.commit()
    flash("College deleted.", "info")
    return redirect(url_for("admin.manage_college"))


# ─── COURSE EDIT / DELETE ─────────────────────────────────────
@admin_bp.route("/course/edit/<int:cid>", methods=["POST"])
@login_required
def edit_course(cid):
    c = Course.query.get_or_404(cid)
    c.name     = request.form.get("name", c.name).strip()
    c.duration = request.form.get("duration", c.duration or "").strip()
    db.session.commit()
    flash("Course updated.", "success")
    return redirect(url_for("admin.manage_course"))

@admin_bp.route("/course/delete/<int:cid>", methods=["POST"])
@login_required
def delete_course(cid):
    c = Course.query.get_or_404(cid)
    db.session.delete(c)
    db.session.commit()
    flash("Course deleted.", "info")
    return redirect(url_for("admin.manage_course"))


# ─── YEAR EDIT / DELETE ───────────────────────────────────────
@admin_bp.route("/year/edit/<int:yid>", methods=["POST"])
@login_required
def edit_year(yid):
    y = Year.query.get_or_404(yid)
    y.year_name = request.form.get("year_name", y.year_name).strip()
    y.course_id = request.form.get("course_id", y.course_id)
    db.session.commit()
    flash("Year updated.", "success")
    return redirect(url_for("admin.manage_year"))

@admin_bp.route("/year/delete/<int:yid>", methods=["POST"])
@login_required
def delete_year(yid):
    y = Year.query.get_or_404(yid)
    db.session.delete(y)
    db.session.commit()
    flash("Year deleted.", "info")
    return redirect(url_for("admin.manage_year"))


# ─── SEMESTER EDIT / DELETE ───────────────────────────────────
@admin_bp.route("/semester/edit/<int:sid>", methods=["POST"])
@login_required
def edit_semester(sid):
    s = Semester.query.get_or_404(sid)
    s.semester_no = request.form.get("semester_no", s.semester_no)
    s.year_id     = request.form.get("year_id", s.year_id)
    db.session.commit()
    flash("Semester updated.", "success")
    return redirect(url_for("admin.manage_semester"))

@admin_bp.route("/semester/delete/<int:sid>", methods=["POST"])
@login_required
def delete_semester(sid):
    s = Semester.query.get_or_404(sid)
    db.session.delete(s)
    db.session.commit()
    flash("Semester deleted.", "info")
    return redirect(url_for("admin.manage_semester"))


# ─── SUBJECT EDIT / DELETE ────────────────────────────────────
@admin_bp.route("/subject/edit/<int:sid>", methods=["POST"])
@login_required
def edit_subject(sid):
    s = Subject.query.get_or_404(sid)
    s.name        = request.form.get("name", s.name).strip()
    s.semester_id = request.form.get("semester_id", s.semester_id)
    db.session.commit()
    flash("Subject updated.", "success")
    return redirect(url_for("admin.manage_subject"))

@admin_bp.route("/subject/delete/<int:sid>", methods=["POST"])
@login_required
def delete_subject(sid):
    s = Subject.query.get_or_404(sid)
    db.session.delete(s)
    db.session.commit()
    flash("Subject deleted.", "info")
    return redirect(url_for("admin.manage_subject"))
