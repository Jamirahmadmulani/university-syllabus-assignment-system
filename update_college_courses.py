"""
Run: python update_college_courses.py
PDF se exact college-course mapping update karta hai database mein.
"""

from app import app
from models.models import db, College, Course, CollegeCourse

# PDF se exact mapping - college name (partial match) -> courses list
EXACT_MAPPING = {
    # 1
    "A.R. Burla Mahila Vanijya Mahavidyalaya": ["B.A.", "B.Com.", "B.C.A.", "M.Com."],
    # 2
    "Bhai Channusing Chandelee College of Social Work": [],  # M.S.W. - not in system
    # 3
    "Shri. Sushilkumar Shinde Sharirik Shikshan": [],  # B.P.Ed. - not in system
    # 4
    "Chhatrapati Shivaji Night College": ["B.A.", "B.Com.", "M.A.", "M.Com."],
    # 5
    "College of Architecture, Solapur": ["B.Arch."],
    # 6
    "Dakshin Solapur Taluka Shikshan Mandal": ["B.Pharm."],
    # 7
    "D.B.F. Dayanand College of Arts & Science": ["B.A.", "B.Com.", "B.Sc.", "M.A.", "M.Sc."],
    # 8
    "D.A.V. Velankar College of Commerce": ["B.Com.", "B.C.A.", "M.Com."],
    # 9
    "D.P.B. Dayanand College of Education": ["B.Ed.", "M.Ed."],
    # 10
    "D.G.B. Dayanand Law College": ["LL.B."],
    # 11
    "Hiraachand Nemchand College of Commerce": ["B.Com.", "B.C.A.", "B.B.A.", "M.Com."],
    # 12
    "Kasturbai College of Education": ["B.Ed.", "M.Ed."],
    # 13
    "Prin. K.P. Mangalvedhekar": ["B.B.A.", "B.C.A.", "M.B.A."],
    # 14
    "Laxmibai Bhaurao Patil Mahila Mahavidyalaya": ["B.A.", "B.Sc.", "B.Sc.(ECS)", "M.A.", "M.Sc."],
    # 15
    "Sangameshwar College": ["B.A.", "B.Com.", "B.Sc.", "B.B.A.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Com.", "M.Sc."],
    # 16
    "Solapur Social Association's College of Education": ["B.Ed."],
    # 17
    "Solapur Social Association's Arts & Commerce": ["B.A.", "B.Com.", "M.A."],
    # 18
    "Sharadchandra Pawar Arts": ["B.A.", "B.Com."],
    # 19
    "Union Education Society": ["B.A.", "B.Com.", "B.C.A.", "M.A."],
    # 20
    "Vasundhara Kala Mahavidyalaya": ["B.A.", "B.C.A."],
    # 21
    "Walchand College of Arts & Science": ["B.A.", "B.Com.", "B.Sc.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Com.", "M.Sc.", "M.C.A."],
    # 22
    "Walchand Institute of Technology": ["B.Tech.", "M.B.A.", "M.C.A."],
    # 23
    "V.G. Shivdare Arts": ["B.A.", "B.Com.", "B.Sc."],
    # 24
    "Deshbhakt Harinnarayan Bankatlal Soni": ["B.Com.", "B.C.A.", "B.Sc.(ECS)"],
    # 25
    "Shri Viratapasvi Channaveer": ["B.Ed."],
    # 26
    "N.B. Navale Sinhgad College of Engineering": ["B.Tech."],
    # 27
    "Sinhgad School of Computer Studies": ["M.Sc.", "M.C.A."],
    # 28
    "Sangameshwar Night College": ["B.A.", "B.Com."],
    # 29
    "College of Architecture (SES)": ["B.Arch."],
    # 30
    "Sw. Vishnupant": ["LL.B."],
    # 31
    "Sw. Anuradha Dhobale": ["LL.B."],
    # 32
    "Mauli Mahavidyalaya, Vadala": ["B.A."],
    # 33
    "Lokmangal Vigyan va Udyojakata": ["B.Com.", "B.Sc.", "M.Sc."],
    # 34
    "Brahmadeo Dada Mane Institute": ["B.Tech.", "M.B.A."],
    # 35
    "Mauli Shikshanshastra": ["B.Ed.", "M.Ed."],
    # 36
    "Swami Vivekananda Institute of Technology": ["B.Tech.", "M.B.A.", "M.C.A."],
    # 37
    "Santosh Bhimrao Patil Arts": ["B.A.", "B.Com.", "B.Sc."],
    # 38
    "Ascent College Solapur": ["B.Sc."],
    # 39
    "Global Village Arts": ["B.A.", "B.Com.", "B.Sc."],
    # 40
    "Dr. Asadullah Khan College": ["B.A.", "B.Com.", "B.Sc."],
    # 41
    "Subhash Law College": ["LL.B."],
    # 42
    "C.B. Khedgij Basaveshwar": ["B.A.", "B.Com.", "B.Sc.", "B.C.A.", "M.A.", "M.Sc.", "M.Com."],
    # 43
    "Matoshri Laxmibai Mhetre College of Education": ["B.Ed."],
    # 44
    "BBA & BCA Mahavidyalaya, Akkalkot": ["B.B.A.", "B.C.A.", "B.Sc.(ECS)"],
    # 45
    "Matoshri Gurubasavva Kalyanashetti": ["B.A.", "B.Com.", "B.Sc."],
    # 46
    "B.P. Sulakhe Commerce College": ["B.Com.", "B.C.A.", "M.Com."],
    # 47
    "College of Education, Barshi": ["B.Ed.", "B.P.Ed.", "M.Ed.", "M.P.Ed."],
    # 48
    "Jai Jagdamba Shikshanshastra Mahavidyalaya, Vairag": ["B.Ed."],
    # 49
    "Rajrshi Shahu Law College": ["LL.B.", "M.Com."],  # LL.B., B.A.LL.B., LL.M
    # 50
    "Shri Shivaji Mahavidyalaya, Barshi": ["B.A.", "B.Sc.", "M.A.", "M.Sc."],
    # 51
    "Shriman Yogesh Sopal College": [],  # Closed
    # 52
    "Shriman Bhausaheb Zhadbuke Mahavidyalaya, Barshi": ["B.A.", "B.Sc.", "B.B.A.", "B.C.A."],
    # 53
    "Sau. Suvarnalata Gandhi": ["B.A."],
    # 54
    "Hemaji Chandele College": ["B.Sc."],
    # 55
    "Jai Jagdamba M.Ed. Mahavidyalaya": [],  # Closed
    # 56
    "Shri. Sachin T. Patil Shikshanshastra": [],  # Closed
    # 57
    "Shri Swami Samarth M.Ed.": [],  # Closed
    # 58
    "Shri Swami Samarth Shikshanshastra Mahavidyalaya, Barshi": [],  # Closed
    # 59
    "Sojar Teacher Training Centre": ["B.Ed."],
    # 60
    "M.I.T. College of Railway Engineering": ["B.Tech."],
    # 61
    "Sau. Prematai Patil Arts": ["B.A.", "B.Com.", "B.Sc."],
    # 62
    "M.I.T. Arts, Commerce & Science College, Barshi": ["B.A.", "B.Com.", "B.Sc."],
    # 63
    "Bharat Mahavidyalaya, Jeur": ["B.A."],
    # 64 - blank in PDF
    # 65
    "Yashwantrao Chavan Mahavidyalaya, Karmala": ["B.A.", "B.Com.", "B.Sc."],
    # 66
    "Pratapsinh Mohite Patil Mahavidyalaya, Karmala": ["B.A.", "M.A."],
    # 67
    "Dr. P.D. Patil College of Computer Science": ["B.C.A."],
    # 68
    "Zhadbuke Mahavidyalaya, Karmala": ["B.C.A."],
    # 69
    "Atal Gyanvardhini Mahavidyalaya": ["B.C.A."],
    # 69b
    "Adharnarayan Nateshwar Mahavidyalaya": ["B.A."],
    # 70
    "Mahatma Phule College of Education, Akluj": ["B.Ed."],
    # 71
    "Shankarrao Mohite Mahavidyalaya, Akluj": ["B.A.", "B.Com.", "B.Sc.", "B.Sc.(ECS)", "B.C.A.", "M.A.", "M.Sc."],
    # 72
    "Sahakar Maharshi Shankarrao Mohite-Patil": ["B.A.", "B.Sc.", "B.Com.", "B.Sc.(ECS)", "B.C.A.", "M.A.", "M.Com.", "M.Sc."],
    # 73
    "Samir Gandhi Kala Mahavidyalaya": ["B.A.", "B.Com.", "B.Sc."],
    # 74
    "Greenfings College": ["B.C.A.", "B.Sc.(ECS)", "M.Sc."],
    # 75
    "Shivratna Institute of Management": ["B.Pharm."],
    # 76
    "Pharmaceutical Mahavidyalaya, Akluj": ["B.Pharm."],
    # 77
    "Shriram Institute of Information Technology": ["B.C.A.", "B.Sc.(ECS)"],
    # 78
    "Shivshambho Mahavidyalaya, Kanher": ["B.A.", "B.Sc.", "B.Sc.(ECS)"],
    # 79
    "Shivshambho Institute of Information Technology": ["B.C.A.", "B.Sc.(ECS)"],
    # 80
    "Dalitmitra Kadam Guruji": ["B.A.", "B.Sc.", "B.Com.", "B.Sc.(ECS)"],
    # 81
    "Shri. Sant Damaji Mahavidyalaya": ["B.A.", "B.Com.", "B.Sc.", "B.C.A."],
    # 82
    "Parvati Tad Shikshanshastra": [],  # Closed
    # 83
    "Madansinh Mohite Patil Vigyan": ["B.Sc."],
    # 84
    "Karmayogi Shri. Ha. Ra. Kavchale": ["B.A.", "B.Sc."],
    # 85
    "Baburao Patil Arts & Science Mahavidyalaya, Angar": ["B.A.", "B.Sc."],
    # 86
    "Deshbhakt Sambhajirao Garad": ["B.A.", "B.Com.", "B.Sc.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Com."],
    # 87
    "Arts & Commerce College, Madha": ["B.A.", "B.Com.", "B.Sc."],
    # 88
    "K.N. Bhise Arts": ["B.A.", "B.Com.", "B.Sc.", "M.Com."],
    # 89
    "Marutirao Harirao Mahadik": ["B.A."],
    # 90
    "Vitthalrao Shinde Arts College": ["B.A."],
    # 91
    "Shikshanshastra Mahavidyalaya, Madha": ["B.Ed."],
    # 92
    "Kai. Ganesh (Kaka) Kulkarni": ["B.Sc."],
    # 93
    "Sveri College of Engineering": ["B.Tech.", "M.B.A.", "M.C.A."],
    # 94
    "Karmaveer Bhaurao Patil Mahavidyalaya, Pandharpur": ["B.A.", "B.Com.", "B.Sc.", "B.Sc.(ECS)", "B.C.A.", "M.A.", "M.Com.", "M.Sc.", "M.C.A."],
    # 95
    "Uma Mahavidyalaya, Pandharpur": ["B.A.", "B.Com.", "B.C.A."],
    # 96
    "Karmaveer Audumbar Patil Law": ["LL.B."],
    # 97
    "Shri Vitthal Education & Research Institute": ["B.Pharm."],
    # 98
    "Baliramdada Bansode Shikshanshastra": ["B.Ed."],
    # 99
    "Uma Shikshanshastra Mahavidyalaya": ["B.Ed."],
    # 100
    "Yashwantbhau Patil Mahavidyalaya": ["B.Ed."],
    # 101
    "Shri Vitthal M.Ed. Mahavidyalaya": [],  # Closed
    # 102
    "Shri Vitthal Shikshanshastra Mahavidyalaya": [],  # Closed
    # 103
    "Institute of Computer & Management Studies, Kasegaon": [],  # Closed
    # 104
    "New Satara College of B.C.A.": ["B.C.A.", "B.Sc.(ECS)"],
    # 105
    "Rajaram Bhosale Shikshanshastra": [],  # Closed
    # 106
    "S.K.N. Sinhgad College of Engineering": ["B.Tech."],
    # 107
    "Shrikrishna Mahavidyalaya, Chale": ["B.A.", "B.Com.", "B.Sc."],
    # 108
    "Sveri Law College": ["LL.B."],
    # 109
    "Kai. Amadar Kakasaheb Salunkhe-Patil": ["B.A."],
    # 110
    "Sangola Mahavidyalaya, Sangola": ["B.A.", "B.Com.", "B.Sc.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Sc.", "M.C.A."],
    # 111
    "Dr. Ganpatrao Deshmukh Mahavidyalaya": ["B.A.", "B.Sc.", "B.Com.", "B.C.A.", "B.Sc.(ECS)", "M.A.", "M.Sc."],
    # 112 - blank in PDF
    # 113
    "Shrimati. Kashibai Navale College of Education": ["B.Ed."],
    # 114
    "Mandesh Mahavidyalaya": ["B.A.", "B.Com.", "B.Sc.", "B.Sc.(ECS)"],
    # 115
    "Mahatma Phule College of Education, Sangola": ["B.Ed."],
    # 116
    "Dipak Aba Salunkhe Patil": ["B.A.", "B.Sc.", "B.Sc.(ECS)", "M.Sc."],
}


def update():
    with app.app_context():
        colleges = College.query.all()
        courses_all = Course.query.all()

        # Build course lookup: name -> Course object
        course_map = {c.name: c for c in courses_all}

        matched = 0
        skipped = 0
        not_found_courses = set()

        for keyword, course_names in EXACT_MAPPING.items():
            # Find college by partial name match
            college = None
            for c in colleges:
                if keyword.lower() in c.name.lower():
                    college = c
                    break

            if not college:
                print(f"  ⚠ College not found for keyword: '{keyword}'")
                skipped += 1
                continue

            # Delete existing mappings
            CollegeCourse.query.filter_by(college_id=college.id).delete()

            # Add new mappings
            added = []
            for cname in course_names:
                course = course_map.get(cname)
                if course:
                    db.session.add(CollegeCourse(college_id=college.id, course_id=course.id))
                    added.append(cname)
                else:
                    not_found_courses.add(cname)

            db.session.flush()
            print(f"  ✓ {college.name[:55]:<55} → {', '.join(added) if added else 'No courses'}")
            matched += 1

        db.session.commit()

        print()
        print(f"Done! Matched: {matched}, Skipped: {skipped}")
        if not_found_courses:
            print(f"Course names not in DB: {not_found_courses}")

        # Final count
        print()
        print("=== Final Summary ===")
        total_with = 0
        total_without = 0
        for c in colleges:
            cnt = CollegeCourse.query.filter_by(college_id=c.id).count()
            if cnt > 0:
                total_with += 1
            else:
                total_without += 1
        print(f"Colleges with courses:    {total_with}")
        print(f"Colleges without courses: {total_without}")
        print(f"Total college-course mappings: {CollegeCourse.query.count()}")


if __name__ == "__main__":
    update()
