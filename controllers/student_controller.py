from flask import Blueprint, render_template, request, jsonify
from models.models import db, University, College, CollegeCourse, Course, Year, Semester, Subject, Resource, ResourceFile
import os
from groq import Groq

student_bp = Blueprint("student", __name__)

# Groq setup
groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY", ""))


@student_bp.route("/")
def index():
    universities = University.query.all()
    return render_template("index.html", universities=universities)


@student_bp.route("/get_colleges", methods=["POST"])
def get_colleges():
    university_id = request.form.get("id")
    colleges = College.query.filter_by(university_id=university_id).order_by(College.name).all()
    return jsonify([{"id": c.id, "name": c.name} for c in colleges])


@student_bp.route("/get_courses", methods=["POST"])
def get_courses():
    """Return courses linked to this college via CollegeCourse mapping."""
    college_id = request.form.get("id")
    mappings = CollegeCourse.query.filter_by(college_id=college_id).all()
    data = []
    for m in mappings:
        c = Course.query.get(m.course_id)
        if c:
            data.append({"id": c.id, "name": c.name, "duration": c.duration or ""})
    data.sort(key=lambda x: x["name"])
    return jsonify(data)


@student_bp.route("/get_years", methods=["POST"])
def get_years():
    course_id = request.form.get("id")
    years = Year.query.filter_by(course_id=course_id).all()
    return jsonify([{"id": y.id, "name": y.year_name} for y in years])


@student_bp.route("/get_semesters", methods=["POST"])
def get_semesters():
    year_id = request.form.get("id")
    semesters = Semester.query.filter_by(year_id=year_id).order_by(Semester.semester_no).all()
    return jsonify([{"id": s.id, "name": f"Semester {s.semester_no}"} for s in semesters])


@student_bp.route("/get_subjects", methods=["POST"])
def get_subjects():
    semester_id = request.form.get("id")
    subjects = Subject.query.filter_by(semester_id=semester_id).order_by(Subject.name).all()
    return jsonify([{"id": s.id, "name": s.name} for s in subjects])


@student_bp.route("/get_resources", methods=["POST"])
def get_resources():
    subject_id  = request.form.get("subject_id")
    category    = request.form.get("category", "")   # optional filter
    query = Resource.query.filter_by(subject_id=subject_id)
    if category and category != "all":
        query = query.filter_by(resource_type=category)
    resources = query.order_by(Resource.created_at.desc()).all()
    data = []
    for r in resources:
        files = [{"name": f.file_name, "path": f.file_path, "type": f.file_type} for f in r.files]
        data.append({
            "id": r.id,
            "title": r.title,
            "description": r.description or "",
            "type": r.resource_type,
            "files": files,
        })
    return jsonify(data)


@student_bp.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "").strip()
    if not user_msg:
        return jsonify({"reply": "Kuch poochho bhai!"})

    # Database se poora context build karo
    universities = University.query.all()
    courses      = Course.query.all()
    colleges     = College.query.order_by(College.name).all()
    subjects     = Subject.query.order_by(Subject.name).all()

    uni_list    = "\n".join([f"- {u.name} ({u.state})" for u in universities])
    course_list = "\n".join([f"- {c.name} ({c.duration})" for c in courses])

    college_course_lines = []
    for col in colleges[:50]:
        mappings = CollegeCourse.query.filter_by(college_id=col.id).all()
        course_names = [Course.query.get(m.course_id).name for m in mappings if Course.query.get(m.course_id)]
        if course_names:
            college_course_lines.append(f"- {col.name} ({col.location or 'N/A'}): {', '.join(course_names)}")

    college_info = "\n".join(college_course_lines)
    subject_list = "\n".join([f"- {s.name}" for s in subjects[:80]])

    system_prompt = f"""Tu Career Bridge System ka AI assistant hai jo Solapur University ke students ki madad karta hai.
Tu sirf is system ke baare mein jawab dega — courses, colleges, subjects, aur study materials ke baare mein.

=== UNIVERSITIES ===
{uni_list}

=== COURSES ===
{course_list}

=== COLLEGES AUR UNKE COURSES ===
{college_info}

=== SUBJECTS ===
{subject_list}

RULES:
- Hinglish mein baat kar (Hindi + English mix)
- Short aur helpful answers do
- Agar koi cheez database mein nahi hai toh honestly bolo
- Study materials ke liye website pe jaake subject select karne ko kaho
- Friendly aur student-friendly tone rakho
"""

    try:
        response = groq_client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_msg}
            ],
            max_tokens=512,
        )
        reply = response.choices[0].message.content.strip()
    except Exception as e:
        reply = "Sorry bhai, abhi AI available nahi hai. Thodi der baad try karo."

    return jsonify({"reply": reply})
