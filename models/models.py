from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class University(db.Model):
    __tablename__ = "universities"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)

    colleges = db.relationship('College', backref='university', lazy=True)


class College(db.Model):
    __tablename__ = "colleges"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)

    university_id = db.Column(db.Integer, db.ForeignKey('universities.id'), nullable=False)

    courses = db.relationship('Course', backref='college', lazy=True)


class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)

    college_id = db.Column(db.Integer, db.ForeignKey('colleges.id'), nullable=False)

    years = db.relationship('Year', backref='course', lazy=True)


class Year(db.Model):
    __tablename__ = "years"

    id = db.Column(db.Integer, primary_key=True)
    year_name = db.Column(db.String(50), nullable=False)

    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)

    semesters = db.relationship('Semester', backref='year', lazy=True)


class Semester(db.Model):
    __tablename__ = "semesters"

    id = db.Column(db.Integer, primary_key=True)
    semester_no = db.Column(db.Integer, nullable=False)

    year_id = db.Column(db.Integer, db.ForeignKey('years.id'), nullable=False)

    subjects = db.relationship('Subject', backref='semester', lazy=True)


class Subject(db.Model):
    __tablename__ = "subjects"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)

    semester_id = db.Column(db.Integer, db.ForeignKey('semesters.id'), nullable=False)


class StudyMaterial(db.Model):
    __tablename__ = "study_materials"

    id = db.Column(db.Integer, primary_key=True)

    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)

    material_type = db.Column(db.String(50), nullable=False)

    title = db.Column(db.String(255))

    file_path = db.Column(db.String(255))

    upload_date = db.Column(db.DateTime, default=db.func.current_timestamp())