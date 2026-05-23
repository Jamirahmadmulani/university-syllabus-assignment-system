"""
Run once: python seed_data.py
Inserts Solapur University, all 115 colleges, common courses,
years, semesters, and sample subjects.
"""

from app import app
from models.models import db, University, College, Course, CollegeCourse, Year, Semester, Subject, User

# ─── ALL 115 COLLEGES ─────────────────────────────────────────
COLLEGES = [
    ("A.R. Burla Mahila Vanijya Mahavidyalaya", "Solapur"),
    ("Bhai Channusing Chandelee College of Social Work", "Solapur"),
    ("Shri. Sushilkumar Shinde Sharirik Shikshan Mahavidyalaya", "Solapur"),
    ("Chhatrapati Shivaji Night College of Arts & Commerce", "Solapur"),
    ("College of Architecture, Solapur", "Solapur"),
    ("Dakshin Solapur Taluka Shikshan Mandal's College of Pharmacy", "Solapur"),
    ("D.B.F. Dayanand College of Arts & Science", "Solapur"),
    ("D.A.V. Velankar College of Commerce", "Solapur"),
    ("D.P.B. Dayanand College of Education", "Solapur"),
    ("D.G.B. Dayanand Law College", "Solapur"),
    ("Hiraachand Nemchand College of Commerce (Autonomous)", "Solapur"),
    ("Kasturbai College of Education", "Solapur"),
    ("Prin. K.P. Mangalvedhekar Institute of Management", "Solapur"),
    ("Laxmibai Bhaurao Patil Mahila Mahavidyalaya", "Solapur"),
    ("Sangameshwar College (Autonomous)", "Solapur"),
    ("Solapur Social Association's College of Education", "Solapur"),
    ("Solapur Social Association's Arts & Commerce College", "Solapur"),
    ("Sharadchandra Pawar Arts, Commerce & Science Mahavidyalaya", "Solapur"),
    ("Union Education Society's Mahila Mahavidyalaya", "Solapur"),
    ("Vasundhara Kala Mahavidyalaya, Jule Solapur", "Solapur"),
    ("Walchand College of Arts & Science (Autonomous)", "Solapur"),
    ("Walchand Institute of Technology (Autonomous)", "Solapur"),
    ("V.G. Shivdare Arts, Commerce & Science Mahavidyalaya", "Solapur"),
    ("Deshbhakt Harinnarayan Bankatlal Soni College", "Solapur"),
    ("Shri Viratapasvi Channaveer Shivaacharya B.Ed. College", "Solapur"),
    ("N.B. Navale Sinhgad College of Engineering, Kegaon", "Kegaon, Solapur"),
    ("Sinhgad School of Computer Studies, Kegaon", "Kegaon, Solapur"),
    ("Sangameshwar Night College", "Solapur"),
    ("College of Architecture (SES)", "Solapur"),
    ("Sw. Vishnupant (Tatysaheb) Kothe Law College", "Solapur"),
    ("Sw. Anuradha Dhobale Law College, Jule Solapur", "Solapur"),
    ("Mauli Mahavidyalaya, Vadala", "North Solapur"),
    ("Lokmangal Vigyan va Udyojakata Mahavidyalaya, Vadala", "North Solapur"),
    ("Brahmadeo Dada Mane Institute of Technology, Belati", "North Solapur"),
    ("Mauli Shikshanshastra Mahavidyalaya, Vadala", "North Solapur"),
    ("Swami Vivekananda Institute of Technology", "North Solapur"),
    ("Santosh Bhimrao Patil Arts, Commerce & Science Mahavidyalaya, Mandrup", "South Solapur"),
    ("Ascent College Solapur, Kandalganv", "South Solapur"),
    ("Global Village Arts, Science & Commerce Mahavidyalaya, Boramani", "South Solapur"),
    ("Dr. Asadullah Khan College of Arts, Commerce & Science, Kumbhari", "South Solapur"),
    ("Subhash Law College, Shankarnagar", "South Solapur"),
    ("C.B. Khedgij Basaveshwar Science, Raja Vijaysinh Commerce, Raja Jaysinh Arts College, Akkalkot", "Akkalkot"),
    ("Matoshri Laxmibai Mhetre College of Education, Akkalkot", "Akkalkot"),
    ("BBA & BCA Mahavidyalaya, Akkalkot", "Akkalkot"),
    ("Matoshri Gurubasavva Kalyanashetti Mahila Mahavidyalaya, Akkalkot", "Akkalkot"),
    ("B.P. Sulakhe Commerce College, Barshi", "Barshi"),
    ("College of Education, Barshi", "Barshi"),
    ("Jai Jagdamba Shikshanshastra Mahavidyalaya, Vairag", "Barshi"),
    ("Rajrshi Shahu Law College, Barshi", "Barshi"),
    ("Shri Shivaji Mahavidyalaya, Barshi", "Barshi"),
    ("Shriman Yogesh Sopal College, Pangri", "Barshi"),
    ("Shriman Bhausaheb Zhadbuke Mahavidyalaya, Barshi", "Barshi"),
    ("Sau. Suvarnalata Gandhi Mahavidyalaya, Vairag", "Barshi"),
    ("Hemaji Chandele College, Shelgaon", "Barshi"),
    ("Jai Jagdamba M.Ed. Mahavidyalaya, Vairag", "Barshi"),
    ("Shri. Sachin T. Patil Shikshanshastra Mahavidyalaya, Rui", "Barshi"),
    ("Shri Swami Samarth M.Ed. Mahavidyalaya, Barshi", "Barshi"),
    ("Shri Swami Samarth Shikshanshastra Mahavidyalaya, Barshi", "Barshi"),
    ("Sojar Teacher Training Centre, Barshi", "Barshi"),
    ("M.I.T. College of Railway Engineering & Research, Jamgaon", "Barshi"),
    ("Sau. Prematai Patil Arts, Commerce & Science Mahavidyalaya, Gaudgaon", "Barshi"),
    ("M.I.T. Arts, Commerce & Science College, Barshi", "Barshi"),
    ("Bharat Mahavidyalaya, Jeur", "Karmala"),
    ("Yashwantrao Chavan Mahavidyalaya, Karmala", "Karmala"),
    ("Pratapsinh Mohite Patil Mahavidyalaya, Karmala", "Karmala"),
    ("Dr. P.D. Patil College of Computer Science & Mgmt Studies, Zhare", "Karmala"),
    ("Zhadbuke Mahavidyalaya, Karmala", "Karmala"),
    ("Atal Gyanvardhini Mahavidyalaya, Jeur", "Karmala"),
    ("Adharnarayan Nateshwar Mahavidyalaya, Velapur", "Malshiras"),
    ("Mahatma Phule College of Education, Akluj", "Malshiras"),
    ("Shankarrao Mohite Mahavidyalaya, Akluj", "Malshiras"),
    ("Sahakar Maharshi Shankarrao Mohite-Patil Mahavidyalaya, Natepute", "Malshiras"),
    ("Samir Gandhi Kala Mahavidyalaya, Malshiras", "Malshiras"),
    ("Greenfings College of Computer & Technology, Akluj", "Malshiras"),
    ("Shivratna Institute of Management Studies, Akluj", "Malshiras"),
    ("Pharmaceutical Mahavidyalaya, Akluj", "Malshiras"),
    ("Shriram Institute of Information Technology, Paniv-Akluj", "Malshiras"),
    ("Shivshambho Mahavidyalaya, Kanher", "Malshiras"),
    ("Shivshambho Institute of Information Technology, Jalbhavi", "Malshiras"),
    ("Dalitmitra Kadam Guruji Vigyan Mahavidyalaya, Mangalwedha", "Mangalwedha"),
    ("Shri. Sant Damaji Mahavidyalaya, Mangalwedha", "Mangalwedha"),
    ("Parvati Tad Shikshanshastra Mahavidyalaya, Mangalwedha", "Mangalwedha"),
    ("Madansinh Mohite Patil Vigyan Mahavidyalaya, Mangalwedha", "Mangalwedha"),
    ("Karmayogi Shri. Ha. Ra. Kavchale Arts & Science Mahavidyalaya, Borale", "Mangalwedha"),
    ("Baburao Patil Arts & Science Mahavidyalaya, Angar", "Mohol"),
    ("Deshbhakt Sambhajirao Garad Mahavidyalaya, Mohol", "Mohol"),
    ("Arts & Commerce College, Madha", "Madha"),
    ("K.N. Bhise Arts, Commerce & Vinayakrao Patil Science College, Kurduwadi", "Madha"),
    ("Marutirao Harirao Mahadik College of Arts & Commerce, Modnimb", "Madha"),
    ("Vitthalrao Shinde Arts College, Tembhurni", "Madha"),
    ("Shikshanshastra Mahavidyalaya, Madha", "Madha"),
    ("Kai. Ganesh (Kaka) Kulkarni Vigyan Mahavidyalaya, Madha", "Madha"),
    ("Sveri College of Engineering, Pandharpur (Autonomous)", "Pandharpur"),
    ("Karmaveer Bhaurao Patil Mahavidyalaya, Pandharpur (Autonomous)", "Pandharpur"),
    ("Uma Mahavidyalaya, Pandharpur", "Pandharpur"),
    ("Karmaveer Audumbar Patil Law College, Pandharpur", "Pandharpur"),
    ("Shri Vitthal Education & Research Institute's College of Pharmacy, Pandharpur", "Pandharpur"),
    ("Baliramdada Bansode Shikshanshastra Mahavidyalaya, Chale", "Pandharpur"),
    ("Uma Shikshanshastra Mahavidyalaya, Pandharpur", "Pandharpur"),
    ("Yashwantbhau Patil Mahavidyalaya, Bhose", "Pandharpur"),
    ("Shri Vitthal M.Ed. Mahavidyalaya, Venunagar", "Pandharpur"),
    ("Shri Vitthal Shikshanshastra Mahavidyalaya, Venunagar", "Pandharpur"),
    ("Institute of Computer & Management Studies, Kasegaon", "Pandharpur"),
    ("New Satara College of B.C.A., Pandharpur", "Pandharpur"),
    ("Rajaram Bhosale Shikshanshastra Mahavidyalaya, Karole", "Pandharpur"),
    ("S.K.N. Sinhgad College of Engineering, Korti", "Pandharpur"),
    ("Shrikrishna Mahavidyalaya, Chale", "Pandharpur"),
    ("Sveri Law College, Pandharpur", "Pandharpur"),
    ("Kai. Amadar Kakasaheb Salunkhe-Patil Arts & Science College, Javale", "Sangola"),
    ("Sangola Mahavidyalaya, Sangola", "Sangola"),
    ("Dr. Ganpatrao Deshmukh Mahavidyalaya, Sangola", "Sangola"),
    ("Shrimati. Kashibai Navale College of Education, Kamalapur", "Sangola"),
    ("Mandesh Mahavidyalaya, Junonee", "Sangola"),
    ("Mahatma Phule College of Education, Sangola", "Sangola"),
    ("Dipak Aba Salunkhe Patil Mahavidyalaya, Kole", "Sangola"),
]

# ─── COMMON COURSES with Years, Semesters, Subjects ───────────
COURSES_DATA = {
    "B.A.": {
        "duration": "3 Years",
        "years": {
            "First Year":  {1: ["Compulsory English", "Marathi / Hindi", "Foundation Course", "Optional Subject I", "Optional Subject II"],
                            2: ["Compulsory English", "Marathi / Hindi", "Foundation Course", "Optional Subject I", "Optional Subject II"]},
            "Second Year": {3: ["Compulsory English", "Optional Subject I", "Optional Subject II", "Optional Subject III"],
                            4: ["Compulsory English", "Optional Subject I", "Optional Subject II", "Optional Subject III"]},
            "Third Year":  {5: ["Optional Subject I", "Optional Subject II", "Optional Subject III", "Project / Dissertation"],
                            6: ["Optional Subject I", "Optional Subject II", "Optional Subject III", "Viva Voce"]},
        },
    },
    "B.Com.": {
        "duration": "3 Years",
        "years": {
            "First Year":  {1: ["Financial Accounting", "Business Economics", "Business Mathematics & Statistics", "Business Communication", "Foundation Course"],
                            2: ["Corporate Accounting", "Business Law", "Business Organisation & Management", "Environmental Studies", "Foundation Course II"]},
            "Second Year": {3: ["Advanced Accounting", "Auditing", "Cost Accounting", "Banking & Finance", "Computer Application in Business"],
                            4: ["Financial Management", "Tax Procedures & Practice", "Business Regulatory Framework", "Marketing Management", "E-Commerce"]},
            "Third Year":  {5: ["Advanced Financial Accounting", "Direct & Indirect Taxes", "Management Accounting", "Entrepreneurship Development", "Export-Import Procedures"],
                            6: ["Advanced Cost Accounting", "Insurance", "Cooperative Management", "Project Work", "Viva Voce"]},
        },
    },
    "B.Sc.": {
        "duration": "3 Years",
        "years": {
            "First Year":  {1: ["Mathematics / Physics / Chemistry / Biology (as per group)", "English", "Foundation Course"],
                            2: ["Mathematics / Physics / Chemistry / Biology (as per group)", "English", "Environmental Science"]},
            "Second Year": {3: ["Core Science I", "Core Science II", "Allied Subject", "Practical I"],
                            4: ["Core Science I", "Core Science II", "Allied Subject", "Practical II"]},
            "Third Year":  {5: ["Core Science I", "Core Science II", "Elective", "Project Work"],
                            6: ["Core Science I", "Core Science II", "Elective", "Viva Voce"]},
        },
    },
    "B.C.A.": {
        "duration": "3 Years",
        "years": {
            "First Year":  {1: ["Programming in C", "Mathematics I", "Digital Electronics", "Communication Skills", "PC Software Lab"],
                            2: ["Data Structures using C", "Mathematics II", "Operating Systems", "Financial Accounting", "Data Structures Lab"]},
            "Second Year": {3: ["DBMS", "Java Programming", "Computer Networks", "Software Engineering", "DBMS Lab"],
                            4: ["Advanced Java", "Web Technologies", "System Analysis & Design", "Linux Lab", "Web Lab"]},
            "Third Year":  {5: ["Python Programming", "Mobile App Development", "Cyber Security", "Python Lab", "Project I"],
                            6: ["Cloud Computing", "Artificial Intelligence", "Internship / Project II", "Viva Voce", "Seminar"]},
        },
    },
    "B.B.A.": {
        "duration": "3 Years",
        "years": {
            "First Year":  {1: ["Principles of Management", "Business Economics", "Business Mathematics", "Communication Skills", "Financial Accounting"],
                            2: ["Organisational Behaviour", "Business Statistics", "Marketing Management", "Business Law", "Environmental Management"]},
            "Second Year": {3: ["Human Resource Management", "Financial Management", "Production & Operations Mgmt", "Research Methodology", "Computer Application"],
                            4: ["Entrepreneurship Development", "International Business", "Strategic Management", "Taxation", "E-Commerce"]},
            "Third Year":  {5: ["Management Information System", "Project Management", "Supply Chain Management", "Summer Internship Report", "Elective I"],
                            6: ["Business Ethics", "Business Policy", "Elective II", "Project Work", "Viva Voce"]},
        },
    },
    "B.Sc.(ECS)": {
        "duration": "3 Years",
        "years": {
            "First Year":  {1: ["Electronics I", "Computer Science I", "Statistics I", "Practical I"],
                            2: ["Electronics II", "Computer Science II", "Statistics II", "Practical II"]},
            "Second Year": {3: ["Electronics III", "Computer Science III", "Statistics III", "Practical III"],
                            4: ["Electronics IV", "Computer Science IV", "Statistics IV", "Practical IV"]},
            "Third Year":  {5: ["Electronics V", "Computer Science V", "Statistics V", "Project Work"],
                            6: ["Electronics VI", "Computer Science VI", "Statistics VI", "Viva Voce"]},
        },
    },
    "M.Com.": {
        "duration": "2 Years",
        "years": {
            "First Year":  {1: ["Advanced Accounting", "Managerial Economics", "Research Methodology", "Business Finance"],
                            2: ["Advanced Auditing", "Strategic Management", "Organisational Behaviour", "Computer Applications"]},
            "Second Year": {3: ["Advanced Cost Accounting", "Financial Markets", "International Business", "Elective Paper I"],
                            4: ["Project Work", "Viva Voce", "Seminar", "Elective Paper II"]},
        },
    },
    "M.A.": {
        "duration": "2 Years",
        "years": {
            "First Year":  {1: ["Core Paper I", "Core Paper II", "Core Paper III", "Foundation Elective"],
                            2: ["Core Paper IV", "Core Paper V", "Core Paper VI", "Research Methodology"]},
            "Second Year": {3: ["Specialisation I", "Specialisation II", "Elective I", "Dissertation / Project"],
                            4: ["Specialisation III", "Specialisation IV", "Elective II", "Viva Voce"]},
        },
    },
    "M.Sc.": {
        "duration": "2 Years",
        "years": {
            "First Year":  {1: ["Core Science I", "Core Science II", "Practical I", "Research Methods"],
                            2: ["Core Science III", "Core Science IV", "Practical II", "Statistical Analysis"]},
            "Second Year": {3: ["Specialisation I", "Specialisation II", "Practical III", "Project Work"],
                            4: ["Specialisation III", "Elective", "Practical IV", "Viva Voce"]},
        },
    },
    "B.Ed.": {
        "duration": "2 Years",
        "years": {
            "First Year":  {1: ["Childhood & Growing Up", "Contemporary India & Education", "Learning & Teaching", "Language Across Curriculum"],
                            2: ["Assessment for Learning", "Creating Inclusive School", "Drama & Art in Education", "School Internship I"]},
            "Second Year": {3: ["Pedagogy of School Subject I", "Pedagogy of School Subject II", "Optional Course I", "EPC - Reading & Reflecting"],
                            4: ["School Internship II", "Optional Course II", "Dissertation", "Viva Voce"]},
        },
    },
    "LL.B.": {
        "duration": "3 Years",
        "years": {
            "First Year":  {1: ["Jurisprudence", "Law of Contract I", "Constitutional Law I", "Law of Crimes"],
                            2: ["Law of Contract II", "Constitutional Law II", "Family Law I", "Law of Torts"]},
            "Second Year": {3: ["Family Law II", "Administrative Law", "Property Law", "Company Law"],
                            4: ["Civil Procedure Code", "Criminal Procedure Code", "Evidence Act", "Labour Law"]},
            "Third Year":  {5: ["Human Rights", "Environmental Law", "Intellectual Property Rights", "Optional Paper I"],
                            6: ["Practical Training", "Moot Court", "Internship", "Viva Voce"]},
        },
    },
    "B.Tech.": {
        "duration": "4 Years",
        "years": {
            "First Year":  {1: ["Engineering Mathematics I", "Engineering Physics", "Engineering Chemistry", "Basic Electrical Engineering", "Engineering Graphics"],
                            2: ["Engineering Mathematics II", "Engineering Mechanics", "C Programming", "Basic Electronics", "Workshop Practice"]},
            "Second Year": {3: ["Data Structures", "Engineering Mathematics III", "Digital Electronics", "Computer Organisation", "Object Oriented Programming"],
                            4: ["Algorithms", "Operating Systems", "Database Management", "Computer Networks", "Microprocessors"]},
            "Third Year":  {5: ["Software Engineering", "Theory of Computation", "Compiler Design", "Web Technologies", "Elective I"],
                            6: ["Machine Learning", "Cloud Computing", "Information Security", "Elective II", "Mini Project"]},
            "Fourth Year": {7: ["Big Data Analytics", "Internet of Things", "Elective III", "Elective IV", "Project Work I"],
                            8: ["Project Work II", "Seminar", "Internship / Industrial Training", "Viva Voce", "Elective V"]},
        },
    },
    "M.B.A.": {
        "duration": "2 Years",
        "years": {
            "First Year":  {1: ["Management Concepts & OB", "Business Economics", "Financial Accounting", "Marketing Management", "Quantitative Techniques"],
                            2: ["Human Resource Management", "Financial Management", "Operations Management", "Research Methodology", "Business Communication"]},
            "Second Year": {3: ["Strategic Management", "Business Ethics", "Specialisation Elective I", "Specialisation Elective II", "Summer Internship Report"],
                            4: ["Specialisation Elective III", "Specialisation Elective IV", "Project Work", "Viva Voce", "Seminar"]},
        },
    },
    "M.C.A.": {
        "duration": "2 Years",
        "years": {
            "First Year":  {1: ["Discrete Mathematics", "Programming in Python", "Data Structures & Algorithms", "Operating Systems", "DBMS"],
                            2: ["Advanced Java", "Computer Networks", "Software Engineering", "Web Technologies", "Lab Work"]},
            "Second Year": {3: ["Machine Learning", "Cloud Computing", "Mobile Computing", "Elective I", "Project I"],
                            4: ["Big Data", "Information Security", "Elective II", "Project II", "Viva Voce"]},
        },
    },
    "B.Pharm.": {
        "duration": "4 Years",
        "years": {
            "First Year":  {1: ["Pharmaceutical Inorganic Chemistry", "Pharmaceutical Organic Chemistry I", "Human Anatomy & Physiology I", "Remedial Biology / Mathematics", "Pharmaceutics I"],
                            2: ["Pharmaceutical Organic Chemistry II", "Human Anatomy & Physiology II", "Pathophysiology", "Computer Applications in Pharmacy", "Pharmaceutics II"]},
            "Second Year": {3: ["Medicinal Chemistry I", "Physical Pharmaceutics I", "Pharmacognosy I", "Pharmacology I", "Pharmaceutical Microbiology"],
                            4: ["Medicinal Chemistry II", "Physical Pharmaceutics II", "Pharmacognosy II", "Pharmacology II", "Pharmaceutical Jurisprudence"]},
            "Third Year":  {5: ["Industrial Pharmacy I", "Pharmacology III", "Herbal Drug Technology", "Biopharmaceutics & Pharmacokinetics", "Pharmaceutical Biotechnology"],
                            6: ["Industrial Pharmacy II", "Quality Assurance", "Regulatory Affairs", "Social & Preventive Pharmacy", "Elective I"]},
            "Fourth Year": {7: ["Novel Drug Delivery Systems", "Instrumental Methods of Analysis", "Cosmetics & Cosmeceuticals", "Advanced Pharmacognosy", "Elective II"],
                            8: ["Project Work", "Internship", "Seminar", "Viva Voce", "Elective III"]},
        },
    },
    "B.Arch.": {
        "duration": "5 Years",
        "years": {
            "First Year":  {1: ["Architectural Design I", "Building Construction I", "Architectural Graphics", "History of Architecture I", "Visual Arts I"],
                            2: ["Architectural Design II", "Building Construction II", "Theory of Design", "History of Architecture II", "Visual Arts II"]},
            "Second Year": {3: ["Architectural Design III", "Structure I", "Building Services I", "Urban Planning Basics", "Computer Aided Design"],
                            4: ["Architectural Design IV", "Structure II", "Building Services II", "Site Planning", "Professional Practice I"]},
            "Third Year":  {5: ["Architectural Design V", "Structure III", "Environmental Architecture", "Landscape Architecture", "Elective I"],
                            6: ["Architectural Design VI", "Project Management", "Interior Design", "Elective II", "Seminar"]},
            "Fourth Year": {7: ["Thesis Preliminary", "Advanced Structures", "Urban Design", "Elective III", "Professional Practice II"],
                            8: ["Thesis Design", "Conservation Architecture", "Elective IV", "Research Methods", "Viva I"]},
            "Fifth Year":  {9: ["Final Thesis", "Professional Practice III", "Elective V", "Internship Report"],
                            10: ["Final Jury / Viva Voce", "Portfolio Submission", "Seminar", "Project"]},
        },
    },
}

# ─── COLLEGE → COURSES MAPPING ────────────────────────────────
# Based on the college list data provided
COLLEGE_COURSE_MAP = {
    "A.R. Burla Mahila Vanijya Mahavidyalaya": ["B.A.", "B.Com.", "B.C.A.", "M.Com."],
    "Bhai Channusing Chandelee College of Social Work": [],
    "Shri. Sushilkumar Shinde Sharirik Shikshan Mahavidyalaya": [],
    "Chhatrapati Shivaji Night College of Arts & Commerce": ["B.A.", "B.Com.", "M.A.", "M.Com."],
    "College of Architecture, Solapur": ["B.Arch."],
    "Dakshin Solapur Taluka Shikshan Mandal's College of Pharmacy": ["B.Pharm."],
    "D.B.F. Dayanand College of Arts & Science": ["B.A.", "B.Com.", "B.Sc.", "M.A.", "M.Sc."],
    "D.A.V. Velankar College of Commerce": ["B.Com.", "B.C.A.", "M.Com."],
    "D.P.B. Dayanand College of Education": ["B.Ed."],
    "D.G.B. Dayanand Law College": ["LL.B."],
    "Hiraachand Nemchand College of Commerce (Autonomous)": ["B.Com.", "B.C.A.", "B.B.A.", "M.Com."],
    "Kasturbai College of Education": ["B.Ed."],
    "Prin. K.P. Mangalvedhekar Institute of Management": ["B.B.A.", "B.C.A.", "M.B.A."],
    "Laxmibai Bhaurao Patil Mahila Mahavidyalaya": ["B.A.", "B.Sc.", "B.Sc.(ECS)", "M.A.", "M.Sc."],
    "Sangameshwar College (Autonomous)": ["B.A.", "B.Com.", "B.Sc.", "B.B.A.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Com.", "M.Sc."],
    "Solapur Social Association's College of Education": ["B.Ed."],
    "Solapur Social Association's Arts & Commerce College": ["B.A.", "B.Com.", "M.A."],
    "Sharadchandra Pawar Arts, Commerce & Science Mahavidyalaya": ["B.A.", "B.Com."],
    "Union Education Society's Mahila Mahavidyalaya": ["B.A.", "B.Com.", "B.C.A.", "M.A."],
    "Vasundhara Kala Mahavidyalaya, Jule Solapur": ["B.A.", "B.C.A."],
    "Walchand College of Arts & Science (Autonomous)": ["B.A.", "B.Com.", "B.Sc.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Com.", "M.Sc.", "M.C.A."],
    "Walchand Institute of Technology (Autonomous)": ["B.Tech.", "M.B.A.", "M.C.A."],
    "V.G. Shivdare Arts, Commerce & Science Mahavidyalaya": ["B.A.", "B.Com.", "B.Sc."],
    "Deshbhakt Harinnarayan Bankatlal Soni College": ["B.Com.", "B.C.A.", "B.Sc.(ECS)"],
    "Shri Viratapasvi Channaveer Shivaacharya B.Ed. College": ["B.Ed."],
    "N.B. Navale Sinhgad College of Engineering, Kegaon": ["B.Tech."],
    "Sinhgad School of Computer Studies, Kegaon": ["M.Sc.", "M.C.A."],
    "Sangameshwar Night College": ["B.A.", "B.Com."],
    "College of Architecture (SES)": ["B.Arch."],
    "Sw. Vishnupant (Tatysaheb) Kothe Law College": ["LL.B."],
    "Sw. Anuradha Dhobale Law College, Jule Solapur": ["LL.B."],
    "Mauli Mahavidyalaya, Vadala": ["B.A."],
    "Lokmangal Vigyan va Udyojakata Mahavidyalaya, Vadala": ["B.Com.", "B.Sc.", "M.Sc."],
    "Brahmadeo Dada Mane Institute of Technology, Belati": ["B.Tech.", "M.B.A."],
    "Mauli Shikshanshastra Mahavidyalaya, Vadala": ["B.Ed."],
    "Swami Vivekananda Institute of Technology": ["B.Tech.", "M.B.A.", "M.C.A."],
    "Santosh Bhimrao Patil Arts, Commerce & Science Mahavidyalaya, Mandrup": ["B.A.", "B.Com.", "B.Sc."],
    "Ascent College Solapur, Kandalganv": ["B.Sc."],
    "Global Village Arts, Science & Commerce Mahavidyalaya, Boramani": ["B.A.", "B.Com.", "B.Sc."],
    "Dr. Asadullah Khan College of Arts, Commerce & Science, Kumbhari": ["B.A.", "B.Com.", "B.Sc."],
    "Subhash Law College, Shankarnagar": ["LL.B."],
    "C.B. Khedgij Basaveshwar Science, Raja Vijaysinh Commerce, Raja Jaysinh Arts College, Akkalkot": ["B.A.", "B.Com.", "B.Sc.", "B.C.A.", "M.A.", "M.Sc.", "M.Com."],
    "Matoshri Laxmibai Mhetre College of Education, Akkalkot": ["B.Ed."],
    "BBA & BCA Mahavidyalaya, Akkalkot": ["B.B.A.", "B.C.A.", "B.Sc.(ECS)"],
    "Matoshri Gurubasavva Kalyanashetti Mahila Mahavidyalaya, Akkalkot": ["B.A.", "B.Com.", "B.Sc."],
    "B.P. Sulakhe Commerce College, Barshi": ["B.Com.", "B.C.A.", "M.Com."],
    "College of Education, Barshi": ["B.Ed."],
    "Jai Jagdamba Shikshanshastra Mahavidyalaya, Vairag": ["B.Ed."],
    "Rajrshi Shahu Law College, Barshi": ["LL.B."],
    "Shri Shivaji Mahavidyalaya, Barshi": ["B.A.", "B.Sc.", "M.A.", "M.Sc."],
    "Shriman Yogesh Sopal College, Pangri": [],
    "Shriman Bhausaheb Zhadbuke Mahavidyalaya, Barshi": ["B.A.", "B.Sc.", "B.B.A.", "B.C.A."],
    "Sau. Suvarnalata Gandhi Mahavidyalaya, Vairag": ["B.A."],
    "Hemaji Chandele College, Shelgaon": ["B.Sc."],
    "Jai Jagdamba M.Ed. Mahavidyalaya, Vairag": [],
    "Shri. Sachin T. Patil Shikshanshastra Mahavidyalaya, Rui": ["B.Ed."],
    "Shri Swami Samarth M.Ed. Mahavidyalaya, Barshi": [],
    "Shri Swami Samarth Shikshanshastra Mahavidyalaya, Barshi": ["B.Ed."],
    "Sojar Teacher Training Centre, Barshi": ["B.Ed."],
    "M.I.T. College of Railway Engineering & Research, Jamgaon": ["B.Tech."],
    "Sau. Prematai Patil Arts, Commerce & Science Mahavidyalaya, Gaudgaon": ["B.A.", "B.Com.", "B.Sc."],
    "M.I.T. Arts, Commerce & Science College, Barshi": ["B.A.", "B.Com.", "B.Sc."],
    "Bharat Mahavidyalaya, Jeur": ["B.A."],
    "Yashwantrao Chavan Mahavidyalaya, Karmala": ["B.A.", "B.Com.", "B.Sc."],
    "Pratapsinh Mohite Patil Mahavidyalaya, Karmala": ["B.A.", "M.A."],
    "Dr. P.D. Patil College of Computer Science & Mgmt Studies, Zhare": ["B.C.A."],
    "Zhadbuke Mahavidyalaya, Karmala": ["B.C.A."],
    "Atal Gyanvardhini Mahavidyalaya, Jeur": ["B.C.A."],
    "Adharnarayan Nateshwar Mahavidyalaya, Velapur": ["B.A."],
    "Mahatma Phule College of Education, Akluj": ["B.Ed."],
    "Shankarrao Mohite Mahavidyalaya, Akluj": ["B.A.", "B.Com.", "B.Sc.", "B.Sc.(ECS)", "B.C.A.", "M.A.", "M.Sc."],
    "Sahakar Maharshi Shankarrao Mohite-Patil Mahavidyalaya, Natepute": ["B.A.", "B.Sc.", "B.Com.", "B.Sc.(ECS)", "B.C.A.", "M.A.", "M.Com.", "M.Sc."],
    "Samir Gandhi Kala Mahavidyalaya, Malshiras": ["B.A.", "B.Com.", "B.Sc."],
    "Greenfings College of Computer & Technology, Akluj": ["B.C.A.", "B.Sc.(ECS)", "M.Sc."],
    "Shivratna Institute of Management Studies, Akluj": ["B.Pharm."],
    "Pharmaceutical Mahavidyalaya, Akluj": ["B.Pharm."],
    "Shriram Institute of Information Technology, Paniv-Akluj": ["B.C.A.", "B.Sc.(ECS)"],
    "Shivshambho Mahavidyalaya, Kanher": ["B.A.", "B.Sc.", "B.Sc.(ECS)"],
    "Shivshambho Institute of Information Technology, Jalbhavi": ["B.C.A.", "B.Sc.(ECS)"],
    "Dalitmitra Kadam Guruji Vigyan Mahavidyalaya, Mangalwedha": ["B.A.", "B.Sc.", "B.Com.", "B.Sc.(ECS)"],
    "Shri. Sant Damaji Mahavidyalaya, Mangalwedha": ["B.A.", "B.Com.", "B.Sc.", "B.C.A."],
    "Parvati Tad Shikshanshastra Mahavidyalaya, Mangalwedha": ["B.Ed."],
    "Madansinh Mohite Patil Vigyan Mahavidyalaya, Mangalwedha": ["B.Sc."],
    "Karmayogi Shri. Ha. Ra. Kavchale Arts & Science Mahavidyalaya, Borale": ["B.A.", "B.Sc."],
    "Baburao Patil Arts & Science Mahavidyalaya, Angar": ["B.A.", "B.Sc."],
    "Deshbhakt Sambhajirao Garad Mahavidyalaya, Mohol": ["B.A.", "B.Com.", "B.Sc.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Com."],
    "Arts & Commerce College, Madha": ["B.A.", "B.Com.", "B.Sc."],
    "K.N. Bhise Arts, Commerce & Vinayakrao Patil Science College, Kurduwadi": ["B.A.", "B.Com.", "B.Sc.", "M.Com."],
    "Marutirao Harirao Mahadik College of Arts & Commerce, Modnimb": ["B.A."],
    "Vitthalrao Shinde Arts College, Tembhurni": ["B.A."],
    "Shikshanshastra Mahavidyalaya, Madha": ["B.Ed."],
    "Kai. Ganesh (Kaka) Kulkarni Vigyan Mahavidyalaya, Madha": ["B.Sc."],
    "Sveri College of Engineering, Pandharpur (Autonomous)": ["B.Tech.", "M.B.A.", "M.C.A."],
    "Karmaveer Bhaurao Patil Mahavidyalaya, Pandharpur (Autonomous)": ["B.A.", "B.Com.", "B.Sc.", "B.Sc.(ECS)", "B.C.A.", "M.A.", "M.Com.", "M.Sc.", "M.C.A."],
    "Uma Mahavidyalaya, Pandharpur": ["B.A.", "B.Com.", "B.C.A."],
    "Karmaveer Audumbar Patil Law College, Pandharpur": ["LL.B."],
    "Shri Vitthal Education & Research Institute's College of Pharmacy, Pandharpur": ["B.Pharm."],
    "Baliramdada Bansode Shikshanshastra Mahavidyalaya, Chale": ["B.Ed."],
    "Uma Shikshanshastra Mahavidyalaya, Pandharpur": ["B.Ed."],
    "Yashwantbhau Patil Mahavidyalaya, Bhose": ["B.Ed."],
    "Shri Vitthal M.Ed. Mahavidyalaya, Venunagar": [],
    "Shri Vitthal Shikshanshastra Mahavidyalaya, Venunagar": ["B.Ed."],
    "Institute of Computer & Management Studies, Kasegaon": ["B.C.A.", "B.Sc.(ECS)"],
    "New Satara College of B.C.A., Pandharpur": ["B.C.A."],
    "Rajaram Bhosale Shikshanshastra Mahavidyalaya, Karole": ["B.Ed."],
    "S.K.N. Sinhgad College of Engineering, Korti": ["B.Tech."],
    "Shrikrishna Mahavidyalaya, Chale": ["B.A.", "B.Com.", "B.Sc."],
    "Sveri Law College, Pandharpur": ["LL.B."],
    "Kai. Amadar Kakasaheb Salunkhe-Patil Arts & Science College, Javale": ["B.A."],
    "Sangola Mahavidyalaya, Sangola": ["B.A.", "B.Com.", "B.Sc.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Sc.", "M.C.A."],
    "Dr. Ganpatrao Deshmukh Mahavidyalaya, Sangola": ["B.A.", "B.Sc.", "B.Com.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Sc."],
    "Shrimati. Kashibai Navale College of Education, Kamalapur": ["B.Ed."],
    "Mandesh Mahavidyalaya, Junonee": ["B.A.", "B.Com.", "B.Sc.", "B.Sc.(ECS)"],
    "Mahatma Phule College of Education, Sangola": ["B.Ed."],
    "Dipak Aba Salunkhe Patil Mahavidyalaya, Kole": ["B.A.", "B.Sc.", "B.Sc.(ECS)", "M.Sc."],
}


def seed():
    with app.app_context():
        # Skip if already seeded
        if University.query.first():
            print("Data already seeded. Skipping.")
            return

        # 1. University
        uni = University(name="Punyashlok Ahilyadevi Holkar Solapur University", state="Maharashtra")
        db.session.add(uni)
        db.session.flush()

        # 2. Common Courses + Years + Semesters + Subjects
        course_objs = {}
        for course_name, data in COURSES_DATA.items():
            c = Course(name=course_name, duration=data["duration"])
            db.session.add(c)
            db.session.flush()
            course_objs[course_name] = c

            for year_name, sems in data["years"].items():
                y = Year(year_name=year_name, course_id=c.id)
                db.session.add(y)
                db.session.flush()

                for sem_no, subjects in sems.items():
                    s = Semester(semester_no=sem_no, year_id=y.id)
                    db.session.add(s)
                    db.session.flush()

                    for sub_name in subjects:
                        db.session.add(Subject(name=sub_name, semester_id=s.id))

        db.session.flush()

        # 3. Colleges
        college_objs = {}
        for college_name, location in COLLEGES:
            col = College(name=college_name, location=location, university_id=uni.id)
            db.session.add(col)
            db.session.flush()
            college_objs[college_name] = col

        # 4. College ↔ Course mapping
        for college_name, courses in COLLEGE_COURSE_MAP.items():
            col = college_objs.get(college_name)
            if not col:
                continue
            for course_name in courses:
                c = course_objs.get(course_name)
                if c:
                    db.session.add(CollegeCourse(college_id=col.id, course_id=c.id))

        # 5. Default admin user
        from werkzeug.security import generate_password_hash
        admin = User(
            name="Admin",
            email="admin@solapuruniversity.ac.in",
            password=generate_password_hash("admin123"),
            role="admin"
        )
        db.session.add(admin)

        db.session.commit()
        print(f"Seeded: 1 university, {len(COLLEGES)} colleges, {len(COURSES_DATA)} courses.")
        print("Admin login: admin@solapuruniversity.ac.in / admin123")


if __name__ == "__main__":
    seed()
