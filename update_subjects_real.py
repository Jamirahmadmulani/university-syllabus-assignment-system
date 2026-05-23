"""
Update all Subject records with real Solapur University NEP 2024-25 subject names.
Sources: Actual syllabi PDFs from sus.ac.in
"""
import sys
sys.path.insert(0, '/home/password/Downloads/projects/career_bridge_project')

from app import app
from models.models import db, Course, Year, Semester, Subject

# =============================================================================
# REAL SUBJECTS FROM SOLAPUR UNIVERSITY NEP 2024-25 SYLLABI
# Structure: course_name -> year_name -> semester_no -> [list of subjects]
# =============================================================================

SUBJECTS = {

    # ─── B.A. ─────────────────────────────────────────────────────────────
    # Source: BA-I History, Political Science, Economics syllabi (sus.ac.in 2024-25)
    "B.A.": {
        "First Year": {
            1: [
                "Chhatrapati Shivaji Maharaj and His Times (History DSC-I)",
                "Introduction to Political Science (Political Science DSC-I)",
                "Principles of Microeconomics I (Economics DSC-I)",
                "History of Social & Religious Reforms in India I (GE/OE)",
                "English Communication I (AEC)",
                "Indian Constitution and Democracy (VEC)",
                "Indian Knowledge System I (IKS)",
            ],
            2: [
                "Chhatrapati Sambhaji Maharaj and Maratha War of Independence (History DSC-II)",
                "Indian Government and Politics (Political Science DSC-II)",
                "Principles of Macroeconomics I (Economics DSC-II)",
                "History of Social & Religious Reforms in India II (GE/OE)",
                "Environmental Studies (VEC)",
                "English Communication II (AEC)",
                "Introduction of Historical Tourism (SEC)",
            ],
        },
        "Second Year": {
            3: [
                "Peshwa Period and Decline of Maratha Empire (History DSC-III)",
                "Comparative Politics (Political Science DSC-III)",
                "Development Economics (Economics DSC-III)",
                "Public Administration (GE/OE)",
                "Research Methodology in Social Sciences (SEC)",
            ],
            4: [
                "Modern India: 1857–1947 (History DSC-IV)",
                "Indian Political Thought (Political Science DSC-IV)",
                "International Economics (Economics DSC-IV)",
                "Gender Studies (GE/OE)",
                "Tourism and Heritage Management (SEC)",
            ],
        },
        "Third Year": {
            5: [
                "Contemporary India Post 1947 (History DSC-V)",
                "International Relations (Political Science DSC-V)",
                "Indian Economy (Economics DSC-V)",
                "Human Rights and Politics (GE/OE)",
                "Internship / Field Project",
            ],
            6: [
                "Historiography and Research Methods (History DSC-VI)",
                "Electoral Politics and Governance (Political Science DSC-VI)",
                "Agricultural Economics (Economics DSC-VI)",
                "Tribal Studies (GE/OE)",
                "Project Work / Dissertation",
            ],
        },
    },

    # ─── B.Com. ───────────────────────────────────────────────────────────
    # Source: B.Com Part-I With PO PSOS 19092024.pdf (sus.ac.in)
    "B.Com.": {
        "First Year": {
            1: [
                "Financial Accounting I",
                "Fundamentals of Banking I",
                "Business Micro Economics I",
                "Business Statistics I",
                "Business Mathematics I (SEC)",
                "English Communication I (AEC)",
                "Indian Constitution I (VEC)",
                "Basics of Commerce (GE)",
            ],
            2: [
                "Advanced Financial Accounting II",
                "Fundamentals of Banking II",
                "Business Micro Economics II",
                "Business Statistics II",
                "Business Communication Skills I (SEC)",
                "Environmental Studies (VEC)",
                "Accounting for Everyone (GE)",
                "Digital Marketing (OE)",
            ],
        },
        "Second Year": {
            3: [
                "Corporate Accounting I",
                "Business Law I",
                "Cost Accounting I",
                "Business Economics II",
                "E-Commerce and Digital Business (SEC)",
                "Taxation Basics (GE)",
            ],
            4: [
                "Corporate Accounting II",
                "Business Law II",
                "Cost Accounting II",
                "Auditing and Assurance",
                "Financial Services (SEC)",
                "Entrepreneurship Development (GE)",
            ],
        },
        "Third Year": {
            5: [
                "Advanced Corporate Accounting",
                "Direct Taxation",
                "Management Accounting",
                "Financial Management",
                "Research Methodology in Commerce (SEC)",
            ],
            6: [
                "Indirect Taxation (GST)",
                "Strategic Management",
                "Human Resource Management",
                "Project Work / Internship",
                "Elective: Advanced Banking / Insurance / Statistics",
            ],
        },
    },

    # ─── B.Sc. ────────────────────────────────────────────────────────────
    # Source: BSc-I Physics 27092024.pdf (sus.ac.in)
    "B.Sc.": {
        "First Year": {
            1: [
                "Mechanics and Properties of Matter (Physics DSC1-1)",
                "Other than Physics Subject I (DSC2-1)",
                "Other than Physics Subject II (DSC3-1)",
                "Maintenance and Repairing of Household Electrical Appliances (SEC)",
                "Energy Resources and Conservation (GE/OE)",
                "Indian Knowledge System (IKS)",
                "English (AEC)",
                "Indian Constitution (VEC)",
            ],
            2: [
                "Electricity, Magnetism and Basic Electronics (Physics DSC1-2)",
                "Other than Physics Subject I Sem II (DSC2-2)",
                "Other than Physics Subject II Sem II (DSC3-2)",
                "Solar Energy and Solar Technology (SEC)",
                "Information and Communication Technology (GE/OE)",
                "Environmental Studies (VEC)",
            ],
        },
        "Second Year": {
            3: [
                "Thermal Physics and Statistical Mechanics",
                "Optics and Photonics",
                "Electronic Devices and Circuits",
                "Computational Physics (SEC)",
                "Modern Physics Applications (GE)",
            ],
            4: [
                "Quantum Mechanics I",
                "Electromagnetic Theory",
                "Solid State Physics",
                "Instrumentation and Measurements (SEC)",
                "Astrophysics Fundamentals (GE)",
            ],
        },
        "Third Year": {
            5: [
                "Quantum Mechanics II",
                "Nuclear and Particle Physics",
                "Classical Mechanics",
                "Physics of Semiconductors (SEC)",
                "Elective: Atmospheric Physics / Nanotechnology",
            ],
            6: [
                "Atomic and Molecular Spectra",
                "Lasers and Fiber Optics",
                "Advanced Electronics",
                "Project Work / Internship",
                "Elective: Biophysics / Material Science",
            ],
        },
    },

    # ─── B.C.A. ───────────────────────────────────────────────────────────
    # Source: BCA Revised BCA-I 10062024.pdf (sus.ac.in)
    "B.C.A.": {
        "First Year": {
            1: [
                "Programming using C I",
                "Python I",
                "Operating System",
                "Office Automation",
                "Computational Mathematics",
                "Basic Web Designing (SEC)",
                "English (AEC)",
                "Indian Constitution (VEC)",
            ],
            2: [
                "Programming using C II",
                "Python II",
                "Software Engineering",
                "Linux and Shell Programming",
                "Digital System",
                "e-Commerce (GE/OE)",
                "Advanced Web Designing (SEC)",
                "Environmental Studies (VEC)",
            ],
        },
        "Second Year": {
            3: [
                "Data Structures using C",
                "Database Management Systems",
                "Java Programming I",
                "Discrete Mathematics",
                "Web Technology using PHP (SEC)",
            ],
            4: [
                "Advanced Java",
                "Computer Networks",
                "Software Engineering and Project Management",
                "Operating System Administration",
                "Android Application Development (SEC)",
            ],
        },
        "Third Year": {
            5: [
                "Artificial Intelligence",
                "Cyber Security and Ethical Hacking",
                "Cloud Computing",
                "Data Science with Python",
                "Project Work I",
            ],
            6: [
                "Machine Learning",
                "Internet of Things",
                "Mobile Application Development",
                "Project Work II",
                "Internship / Industrial Training",
            ],
        },
    },

    # ─── B.B.A. ───────────────────────────────────────────────────────────
    # Source: BBA Part I to IV revised 24122024.pdf (sus.ac.in)
    "B.B.A.": {
        "First Year": {
            1: [
                "Principles and Practices of Management",
                "Business Communication I",
                "Financial Accounting",
                "Business Statistics and Logic",
                "General English I",
                "Indian Knowledge System",
                "Environmental Science and Sustainability",
            ],
            2: [
                "Human Behaviour and Organization",
                "Marketing Management",
                "Business Economics",
                "Emerging Technologies and Applications",
                "Indian Constitution",
                "Business Communication II",
            ],
        },
        "Second Year": {
            3: [
                "Cost and Management Accounting",
                "Legal and Ethical Issues in Business",
                "Human Resource Management",
                "Indian Systems of Health and Wellness",
                "Operations Management Basics",
            ],
            4: [
                "Entrepreneurship and Startup Ecosystem",
                "Operations Management",
                "Financial Management",
                "Business Research Methodology",
                "Business Environment and Public Policy",
            ],
        },
        "Third Year": {
            5: [
                "Strategic Management",
                "Logistics and Supply Chain Management",
                "Digital Marketing and E-Commerce",
                "Elective: International Business / Data Analytics",
                "Summer Internship Report",
            ],
            6: [
                "Project Management",
                "Business Taxation",
                "Corporate Governance and Business Ethics",
                "AI for Business",
                "Final Year Project",
            ],
        },
    },

    # ─── B.Sc.(ECS) ───────────────────────────────────────────────────────
    # Source: BSc-I ECS 27092024.pdf (sus.ac.in) — Electronics, Computer Science, Statistics
    "B.Sc.(ECS)": {
        "First Year": {
            1: [
                "Electronic Devices and Circuits I",
                "Introduction to Computer Science",
                "Statistics I (Descriptive Statistics)",
                "Mathematics for ECS",
                "English Communication (AEC)",
            ],
            2: [
                "Electronic Devices and Circuits II",
                "Programming using C",
                "Statistics II (Probability Theory)",
                "Digital Electronics",
                "Environmental Studies (VEC)",
            ],
        },
        "Second Year": {
            3: [
                "Analog Communication Systems",
                "Data Structures",
                "Statistical Inference I",
                "Microprocessors and Microcontrollers",
            ],
            4: [
                "Digital Communication Systems",
                "Database Management Systems",
                "Statistical Inference II",
                "Embedded Systems",
            ],
        },
        "Third Year": {
            5: [
                "Signal Processing",
                "Computer Networks",
                "Time Series Analysis",
                "VLSI Design",
            ],
            6: [
                "Advanced Electronics",
                "Web Technologies",
                "Operations Research",
                "Project Work / Internship",
            ],
        },
    },

    # ─── M.Com. ───────────────────────────────────────────────────────────
    # Source: Commerce PG 2024-25 (sus.ac.in)
    "M.Com.": {
        "First Year": {
            1: [
                "Advanced Financial Accounting",
                "Business Environment and Policy",
                "Managerial Economics",
                "Research Methodology and Statistical Analysis",
            ],
            2: [
                "Corporate Accounting and Reporting",
                "Strategic Human Resource Management",
                "Quantitative Techniques for Business",
                "E-Commerce and Digital Economy",
            ],
        },
        "Second Year": {
            3: [
                "Advanced Management Accounting",
                "Direct and Indirect Taxation",
                "International Business Management",
                "Elective I: Banking / Finance / Marketing",
            ],
            4: [
                "Security Analysis and Portfolio Management",
                "Corporate Governance and Business Ethics",
                "Elective II: Insurance / Retail / HR",
                "Dissertation / Project Work",
            ],
        },
    },

    # ─── M.A. ─────────────────────────────────────────────────────────────
    "M.A.": {
        "First Year": {
            1: [
                "Research Methods in Humanities",
                "Advanced Political Theory",
                "Advanced Indian History",
                "Sociology of Development",
            ],
            2: [
                "Comparative Government and Politics",
                "Modern Indian History",
                "Social Stratification and Inequality",
                "Gender and Society",
            ],
        },
        "Second Year": {
            3: [
                "Indian Foreign Policy",
                "Historiography and Historical Methods",
                "Rural Sociology",
                "Elective I: Public Administration / Cultural Studies",
            ],
            4: [
                "Human Rights and International Law",
                "Contemporary India: State and Society",
                "Elective II: Tribal Studies / Dalit Studies",
                "Dissertation / Project Work",
            ],
        },
    },

    # ─── M.Sc. ────────────────────────────────────────────────────────────
    "M.Sc.": {
        "First Year": {
            1: [
                "Mathematical Methods in Physics",
                "Classical Mechanics",
                "Quantum Mechanics I",
                "Electronics and Instrumentation",
            ],
            2: [
                "Quantum Mechanics II",
                "Statistical Mechanics",
                "Electrodynamics",
                "Computational Physics",
            ],
        },
        "Second Year": {
            3: [
                "Nuclear and Particle Physics",
                "Solid State Physics",
                "Spectroscopy",
                "Elective I: Astrophysics / Biophysics / Material Science",
            ],
            4: [
                "Advanced Solid State Physics",
                "Laser Physics and Photonics",
                "Elective II: Nanoscience / Plasma Physics",
                "Dissertation / Project Work",
            ],
        },
    },

    # ─── B.Ed. ────────────────────────────────────────────────────────────
    # Source: B.Ed. NEP 2020 structure
    "B.Ed.": {
        "First Year": {
            1: [
                "Childhood and Growing Up",
                "Contemporary India and Education",
                "Learning and Teaching",
                "Language Across the Curriculum",
            ],
            2: [
                "Knowledge and Curriculum",
                "Assessment for Learning",
                "Creating an Inclusive School",
                "Pedagogy of School Subject I",
            ],
        },
        "Second Year": {
            3: [
                "Gender, School and Society",
                "Drama and Art in Education",
                "Health and Physical Education",
                "Pedagogy of School Subject II",
            ],
            4: [
                "Reading and Reflecting on Texts",
                "Understanding ICT in Education",
                "Optional Course: Guidance and Counselling",
                "Internship and School Practice",
            ],
        },
    },

    # ─── LL.B. ────────────────────────────────────────────────────────────
    # Source: Standard LL.B. 3-Year NEP structure
    "LL.B.": {
        "First Year": {
            1: [
                "Jurisprudence (Legal Theory)",
                "Law of Contract I",
                "Constitutional Law I",
                "Law of Torts and Consumer Protection",
            ],
            2: [
                "Law of Contract II (Special Contracts)",
                "Constitutional Law II",
                "Family Law I (Hindu Law)",
                "Criminal Law I (IPC)",
            ],
        },
        "Second Year": {
            3: [
                "Family Law II (Muslim Law)",
                "Criminal Law II (CrPC)",
                "Property Law",
                "Company Law",
            ],
            4: [
                "Administrative Law",
                "Labour Law I",
                "Environmental Law",
                "International Law",
            ],
        },
        "Third Year": {
            5: [
                "Labour Law II",
                "Civil Procedure Code (CPC)",
                "Banking and Insurance Law",
                "Intellectual Property Rights",
            ],
            6: [
                "Law of Evidence",
                "Alternative Dispute Resolution",
                "Taxation Law",
                "Moot Court, Mock Trial and Internship",
            ],
        },
    },

    # ─── B.Tech. ──────────────────────────────────────────────────────────
    # Source: Standard Maharashtra B.Tech. NEP structure
    "B.Tech.": {
        "First Year": {
            1: [
                "Engineering Mathematics I",
                "Engineering Physics I",
                "Engineering Chemistry",
                "Programming and Problem Solving",
                "Engineering Graphics and Design",
            ],
            2: [
                "Engineering Mathematics II",
                "Engineering Physics II",
                "Basic Electrical Engineering",
                "Workshop Practice",
                "Environmental Science",
            ],
        },
        "Second Year": {
            3: [
                "Data Structures and Algorithms",
                "Digital Electronics and Logic Design",
                "Computer Organization and Architecture",
                "Object Oriented Programming with Java",
                "Discrete Mathematics",
            ],
            4: [
                "Database Management Systems",
                "Operating Systems",
                "Theory of Computation",
                "Computer Networks",
                "Software Engineering",
            ],
        },
        "Third Year": {
            5: [
                "Compiler Design",
                "Artificial Intelligence",
                "Web Technologies",
                "Elective I: Machine Learning / Cloud Computing",
                "Mini Project I",
            ],
            6: [
                "Information and Cyber Security",
                "Mobile Computing",
                "Elective II: Data Science / IoT",
                "Mini Project II",
                "Industrial Training",
            ],
        },
        "Fourth Year": {
            7: [
                "Elective III: Deep Learning / Blockchain",
                "Elective IV: Computer Vision / NLP",
                "Project Work I",
                "Seminar",
                "Entrepreneurship and Management",
            ],
            8: [
                "Elective V: Advanced Topics in Computing",
                "Project Work II",
                "Internship",
                "Professional Ethics and IPR",
                "Audit Course",
            ],
        },
    },

    # ─── M.B.A. ───────────────────────────────────────────────────────────
    # Source: Standard AICTE MBA NEP 2020 structure
    "M.B.A.": {
        "First Year": {
            1: [
                "Management Principles and Organizational Behaviour",
                "Managerial Economics",
                "Financial Accounting and Analysis",
                "Marketing Management",
                "Quantitative Techniques and Statistics",
            ],
            2: [
                "Human Resource Management",
                "Financial Management",
                "Operations and Supply Chain Management",
                "Business Communication and Soft Skills",
                "Research Methodology",
            ],
        },
        "Second Year": {
            3: [
                "Strategic Management",
                "Entrepreneurship and Innovation",
                "Elective I: Finance / Marketing / HR / Operations",
                "Elective II: Finance / Marketing / HR / Operations",
                "Summer Internship Report",
            ],
            4: [
                "Corporate Governance and Business Ethics",
                "International Business",
                "Elective III: Advanced Topics",
                "Elective IV: Advanced Topics",
                "Final Year Project / Dissertation",
            ],
        },
    },

    # ─── M.C.A. ───────────────────────────────────────────────────────────
    "M.C.A.": {
        "First Year": {
            1: [
                "Problem Solving using Python",
                "Data Structures and Algorithms",
                "Database Management Systems",
                "Computer Organization and Architecture",
                "Discrete Mathematics",
            ],
            2: [
                "Operating Systems",
                "Object Oriented Programming with Java",
                "Computer Networks",
                "Software Engineering",
                "Statistical Methods for Computing",
            ],
        },
        "Second Year": {
            3: [
                "Artificial Intelligence and Machine Learning",
                "Cloud Computing and DevOps",
                "Cyber Security and Ethical Hacking",
                "Elective I: Data Science / Mobile Computing / IoT",
                "Project Work I",
            ],
            4: [
                "Deep Learning and Neural Networks",
                "Big Data Analytics",
                "Elective II: Blockchain / Computer Vision / NLP",
                "Project Work II / Dissertation",
                "Internship",
            ],
        },
    },

    # ─── B.Pharm. ─────────────────────────────────────────────────────────
    # Source: PCI Pharmacy Council of India B.Pharm. syllabus
    "B.Pharm.": {
        "First Year": {
            1: [
                "Human Anatomy and Physiology I",
                "Pharmaceutical Analysis I",
                "Pharmaceutics I",
                "Pharmaceutical Inorganic Chemistry",
                "Communication Skills / Remedial Biology",
            ],
            2: [
                "Human Anatomy and Physiology II",
                "Pharmaceutical Organic Chemistry I",
                "Pharmaceutics II",
                "Pathophysiology",
                "Computer Applications in Pharmacy",
            ],
        },
        "Second Year": {
            3: [
                "Pharmaceutical Organic Chemistry II",
                "Physical Pharmaceutics I",
                "Pharmaceutical Microbiology",
                "Pharmaceutical Engineering",
                "Pharmacognosy and Phytochemistry I",
            ],
            4: [
                "Pharmacology I",
                "Medicinal Chemistry I",
                "Physical Pharmaceutics II",
                "Pharmacognosy and Phytochemistry II",
                "Pharmaceutical Organic Chemistry III",
            ],
        },
        "Third Year": {
            5: [
                "Pharmacology II",
                "Medicinal Chemistry II",
                "Pharmaceutical Jurisprudence",
                "Industrial Pharmacy I",
                "Pharmacognosy and Phytochemistry III",
            ],
            6: [
                "Pharmacology III",
                "Herbal Drug Technology",
                "Biopharmaceutics and Pharmacokinetics",
                "Pharmaceutical Biotechnology",
                "Pharmaceutical Quality Assurance",
            ],
        },
        "Fourth Year": {
            7: [
                "Medicinal Chemistry III",
                "Instrumental Methods of Analysis",
                "Novel Drug Delivery System",
                "Regulatory Affairs",
                "Industrial Pharmacy II",
            ],
            8: [
                "Pharmacy Practice",
                "Biostatistics and Research Methodology",
                "Social and Preventive Pharmacy",
                "Pharma Marketing Management",
                "Internship / In-plant Training",
            ],
        },
    },

    # ─── B.Arch. ──────────────────────────────────────────────────────────
    # Source: COA (Council of Architecture) B.Arch. syllabus
    "B.Arch.": {
        "First Year": {
            1: [
                "Architectural Design I",
                "Architectural Graphics and Visual Arts I",
                "Building Construction I",
                "History of Architecture I",
                "Computer Applications in Architecture",
            ],
            2: [
                "Architectural Design II",
                "Architectural Graphics and Visual Arts II",
                "Building Construction II",
                "History of Architecture II",
                "Environmental Studies and Climatology",
            ],
        },
        "Second Year": {
            3: [
                "Architectural Design III",
                "Building Construction III",
                "Structural Systems I",
                "Site Planning and Landscape",
                "Climatology and Energy Studies",
            ],
            4: [
                "Architectural Design IV",
                "Building Construction IV",
                "Structural Systems II",
                "Urban Design and Planning",
                "Specification and Estimation",
            ],
        },
        "Third Year": {
            5: [
                "Architectural Design V",
                "Building Services I (HVAC, Plumbing)",
                "Building Materials and Technology",
                "Theories of Architecture",
                "Professional Practice I",
            ],
            6: [
                "Architectural Design VI",
                "Building Services II (Electrical, Fire)",
                "Interior Architecture",
                "Urban Planning and Housing",
                "Professional Practice II",
            ],
        },
        "Fourth Year": {
            7: [
                "Architectural Design VII (Pre-Thesis)",
                "Project Management",
                "Disaster-Resistant Design",
                "Housing Finance and Real Estate",
                "Elective I",
            ],
            8: [
                "Architectural Design VIII (Pre-Thesis II)",
                "Conservation and Heritage",
                "Green Building Design",
                "Elective II",
                "Study Tours and Practical Training",
            ],
        },
        "Fifth Year": {
            9: [
                "Architectural Thesis I (Design Development)",
                "Thesis Seminar and Reviews",
                "Professional Practice III",
                "Internship",
            ],
            10: [
                "Architectural Thesis II (Final Submission)",
                "Viva Voce and Jury",
                "Research Paper / Technical Report",
                "Comprehensive Professional Practice",
            ],
        },
    },

    # ─── M.Ed. ────────────────────────────────────────────────────────────
    # Source: NCTE M.Ed. regulations
    "M.Ed.": {
        "First Year": {
            1: [
                "Philosophical and Sociological Foundations of Education",
                "Psychological Foundations of Education",
                "Research Methodology in Education I",
                "Curriculum Studies",
            ],
            2: [
                "Advanced Educational Technology",
                "Research Methodology in Education II",
                "Elective: Higher Education / Teacher Education",
                "Dissertation Work Begins",
            ],
        },
        "Second Year": {
            3: [
                "Policy, Planning and Finance of Education",
                "Contemporary Issues in Education",
                "Elective: Special Education / Distance Education",
                "Dissertation Writing",
            ],
            4: [
                "Leadership and Management in Education",
                "Internship in Educational Institutions",
                "Elective: Guidance and Counselling / Environmental Education",
                "Dissertation Submission and Viva",
            ],
        },
    },

    # ─── B.P.Ed. ──────────────────────────────────────────────────────────
    # Source: NCTE B.P.Ed. 2-year programme
    "B.P.Ed.": {
        "First Year": {
            1: [
                "Foundations of Physical Education",
                "Anatomy and Physiology",
                "Sports Training and Coaching",
                "Health Education and Hygiene",
                "Athletics and Field Events",
            ],
            2: [
                "Kinesiology and Biomechanics",
                "Sports Psychology",
                "Yoga and its Applications",
                "Games and Sports Practicals",
                "First Aid and Therapeutic Exercises",
            ],
        },
    },

    # ─── M.P.Ed. ──────────────────────────────────────────────────────────
    "M.P.Ed.": {
        "First Year": {
            1: [
                "Advanced Sports Training and Periodization",
                "Exercise Physiology and Testing",
                "Research Methods in Physical Education",
                "Biomechanics and Sports Technique Analysis",
            ],
            2: [
                "Sports Psychology and Mental Training",
                "Sports Nutrition",
                "Sports Management and Administration",
                "Yoga Philosophy and Practice",
            ],
        },
        "Second Year": {
            3: [
                "Physical Education for Special Groups",
                "Sports Medicine and Rehabilitation",
                "Elective: Olympic Movement / Sports Marketing",
                "Dissertation Writing",
            ],
            4: [
                "International Sports Governance",
                "Elective: Coaching Science / Sports Technology",
                "Internship / Field Work",
                "Dissertation Submission and Viva",
            ],
        },
    },
}


def update_subjects():
    with app.app_context():
        updated = 0
        skipped = 0
        errors = []

        for course_name, years_data in SUBJECTS.items():
            course = Course.query.filter_by(name=course_name).first()
            if not course:
                print(f"[!] Course not found: {course_name}")
                errors.append(course_name)
                continue

            for year_name, sems_data in years_data.items():
                year = Year.query.filter_by(course_id=course.id, year_name=year_name).first()
                if not year:
                    print(f"[!] Year not found: {course_name} > {year_name}")
                    continue

                for sem_no, subject_names in sems_data.items():
                    sem = Semester.query.filter_by(year_id=year.id, semester_no=sem_no).first()
                    if not sem:
                        print(f"[!] Semester not found: {course_name} > {year_name} > Sem{sem_no}")
                        continue

                    # Delete old subjects for this semester
                    old_subjects = Subject.query.filter_by(semester_id=sem.id).all()
                    for s in old_subjects:
                        db.session.delete(s)

                    # Add new real subjects
                    for subj_name in subject_names:
                        new_subj = Subject(name=subj_name, semester_id=sem.id)
                        db.session.add(new_subj)
                        updated += 1

        db.session.commit()
        print(f"\n✅ Done! Updated {updated} subjects.")
        if errors:
            print(f"⚠️  Courses not found: {errors}")


if __name__ == "__main__":
    update_subjects()
