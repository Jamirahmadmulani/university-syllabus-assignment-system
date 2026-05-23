"""
Insert REAL syllabus for B.A. Sem 1 all 7 subjects.
Source: sus.ac.in NEP 2024-25 official syllabi PDFs
"""
import sys, os, subprocess
sys.path.insert(0, '/home/password/Downloads/projects/career_bridge_project')

from app import app
from models.models import db, Resource, ResourceFile, Subject
from datetime import datetime

def get_text(path):
    r = subprocess.run(['pdftotext', path, '-'], capture_output=True, text=True, errors='ignore')
    return r.stdout

# ── EXTRACT REAL SYLLABUS TEXT FROM PDFs ──────────────────────────────────────

hist_text = get_text('/tmp/ba_history.pdf')
polsci_text = get_text('/tmp/ba_polsci.pdf')
eco_text = get_text('/tmp/ba_economics.pdf')
iks_text = get_text('/tmp/ba_iks.pdf')
const_text = get_text('/tmp/ba_constitution.pdf')
eng_text = get_text('/tmp/ba_english.pdf')

# ── SUBJECT 461: Chhatrapati Shivaji Maharaj and His Times (History DSC-I) ──
def extract_shivaji():
    idx1 = hist_text.find('Course Name: Chhatrapati Shivaji Maharaj')
    idx2 = hist_text.find('B.A.-I History\n\nCourse Name: - History of Social')
    raw = hist_text[idx1:idx2].strip()
    # Clean up
    lines = [l.strip() for l in raw.split('\n') if l.strip()]
    return '\n'.join(lines)

# ── SUBJECT 462: Introduction to Political Science (Political Science DSC-I) ──
def extract_polsci():
    idx1 = polsci_text.find('Semester-I\nVertical : Major-Mandatory DSC-I')
    idx2 = polsci_text.find('Semester-II', idx1 + 100)
    raw = polsci_text[idx1:idx2].strip()
    lines = [l.strip() for l in raw.split('\n') if l.strip()]
    return '\n'.join(lines)

# ── SUBJECT 463: Principles of Microeconomics I (Economics DSC-I) ──
def extract_economics():
    idx1 = eco_text.find('Semester-I')
    if idx1 < 0:
        idx1 = eco_text.find('Semester I\n')
    idx2 = eco_text.find('Semester-II')
    if idx2 < 0 or idx2 <= idx1:
        idx2 = idx1 + 8000
    raw = eco_text[idx1:idx2].strip()
    lines = [l.strip() for l in raw.split('\n') if l.strip()]
    return '\n'.join(lines)

# ── SUBJECT 464: History of Social & Religious Reforms in India I (GE/OE) ──
def extract_social_reforms():
    idx1 = hist_text.find('Course Name: - History of Social & Religious Reforms')
    idx2 = hist_text.find('Semester – II\nLEVEL', idx1)
    if idx2 < 0 or idx2 <= idx1:
        idx2 = idx1 + 3000
    raw = hist_text[idx1:idx2].strip()
    lines = [l.strip() for l in raw.split('\n') if l.strip()]
    return '\n'.join(lines)

# ── SUBJECT 465: English Communication I (AEC) ──
def extract_english():
    # Find the Sem I English syllabus
    idx1 = eng_text.find('Semester-I\nVertical')
    if idx1 < 0:
        idx1 = eng_text.find('Semester I\nVertical')
    if idx1 < 0:
        idx1 = eng_text.find('B.A., B.Com., B.Sc. English')
        idx1 = eng_text.find('Semester', idx1)
    idx2 = eng_text.find('Semester-II', idx1 + 100)
    if idx2 < 0 or idx2 <= idx1:
        idx2 = idx1 + 6000
    raw = eng_text[idx1:idx2].strip()
    lines = [l.strip() for l in raw.split('\n') if l.strip()]
    return '\n'.join(lines[:80])  # first 80 lines

# ── SUBJECT 466: Indian Constitution and Democracy (VEC) ──
def extract_constitution():
    raw = const_text.strip()
    lines = [l.strip() for l in raw.split('\n') if l.strip()]
    return '\n'.join(lines)

# ── SUBJECT 467: Indian Knowledge System I (IKS) ──
def extract_iks():
    raw = iks_text.strip()
    lines = [l.strip() for l in raw.split('\n') if l.strip()]
    return '\n'.join(lines)


# ── SYLLABUS TEXT FOR EACH SUBJECT ──────────────────────────────────────────

SYLLABI = {
    461: {
        "name": "Chhatrapati Shivaji Maharaj and His Times (History DSC-I)",
        "title": "Syllabus: Chhatrapati Shivaji Maharaj and His Times (1630–1680 A.D.)",
        "description": "Official NEP 2020 Syllabus | B.A. Part-I History | Semester I | Punyashlok Ahilyadevi Holkar Solapur University | 2024-25",
        "content": extract_shivaji,
    },
    462: {
        "name": "Introduction to Political Science (Political Science DSC-I)",
        "title": "Syllabus: Indian Government & Politics (Political Science DSC-I)",
        "description": "Official NEP 2020 Syllabus | B.A. Part-I Political Science | Semester I | Solapur University | 2024-25",
        "content": extract_polsci,
    },
    463: {
        "name": "Principles of Microeconomics I (Economics DSC-I)",
        "title": "Syllabus: Economics-I (Indian Economy-I)",
        "description": "Official NEP 2020 Syllabus | B.A. Part-I Economics | Semester I | Solapur University | 2024-25",
        "content": extract_economics,
    },
    464: {
        "name": "History of Social & Religious Reforms in India I (GE/OE)",
        "title": "Syllabus: History of Social & Religious Reforms in India – I",
        "description": "Official NEP 2020 Syllabus | B.A. Part-I History GE/OE | Semester I | Solapur University | 2024-25",
        "content": extract_social_reforms,
    },
    465: {
        "name": "English Communication I (AEC)",
        "title": "Syllabus: English Communication – I (AEC)",
        "description": "Official NEP 2020 Syllabus | B.A. Part-I English AEC | Semester I | Solapur University | 2024-25",
        "content": extract_english,
    },
    466: {
        "name": "Indian Constitution and Democracy (VEC)",
        "title": "Syllabus: Indian Constitution and Democracy (VEC)",
        "description": "Official NEP 2020 Syllabus | All UG Compulsory | Semester I | Solapur University | 2024-25",
        "content": extract_constitution,
    },
    467: {
        "name": "Indian Knowledge System I (IKS)",
        "title": "Syllabus: Indian Knowledge System – An Introduction (IKS)",
        "description": "Official NEP 2020 Syllabus | B.A. First Year IKS Generic | Semester I | Solapur University | 2024-25",
        "content": extract_iks,
    },
}


def make_syllabus_html(title, description, content_text):
    """Convert plain syllabus text into styled HTML."""
    lines = content_text.split('\n')
    html_lines = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        # Unit headings
        if line.lower().startswith('unit'):
            html_lines.append(f'<div class="unit-heading">{line}</div>')
        # Section headings
        elif any(line.startswith(k) for k in ['Course Name', 'Course Code', 'Course Preamble',
                                               'Course Objectives', 'Course Outcomes',
                                               'Teaching Scheme', 'Examination Scheme',
                                               'Learning Objectives', 'Learning Outcomes',
                                               'List of Reference', 'Preface', 'Preamble',
                                               'Program Preamble', 'Semester']):
            html_lines.append(f'<div class="section-heading">{line}</div>')
        # Numbered points
        elif len(line) >= 2 and line[0].isdigit() and (line[1] == '.' or (len(line) > 2 and line[1].isdigit() and line[2] == '.')):
            html_lines.append(f'<div class="point">• {line}</div>')
        # Bullet points
        elif line.startswith('•') or line.startswith('-') or line.startswith('*'):
            html_lines.append(f'<div class="point">{line}</div>')
        else:
            html_lines.append(f'<div class="text-line">{line}</div>')

    body = '\n'.join(html_lines)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>
  body {{ font-family: 'Segoe UI', Arial, sans-serif; background: #f8fafc; margin: 0; padding: 20px; color: #1e293b; }}
  .container {{ max-width: 860px; margin: 0 auto; background: #fff; border-radius: 14px; box-shadow: 0 4px 24px rgba(0,0,0,.09); overflow: hidden; }}
  .header {{ background: linear-gradient(135deg, #1a3c6e, #2563eb); color: #fff; padding: 28px 32px; }}
  .header h1 {{ margin: 0 0 6px; font-size: 1.3rem; font-weight: 700; line-height: 1.4; }}
  .header p  {{ margin: 0; font-size: .85rem; opacity: .85; }}
  .univ-badge {{ display: inline-block; background: rgba(255,255,255,.2); border-radius: 20px; padding: 3px 14px; font-size: .78rem; margin-bottom: 10px; }}
  .body {{ padding: 28px 32px; }}
  .section-heading {{ font-weight: 700; color: #1a3c6e; font-size: .95rem; margin: 18px 0 6px; border-left: 4px solid #2563eb; padding-left: 10px; }}
  .unit-heading {{ background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 8px; padding: 10px 14px; font-weight: 600; color: #1e40af; margin: 14px 0 6px; font-size: .9rem; }}
  .text-line {{ font-size: .88rem; line-height: 1.7; color: #374151; padding: 1px 0; }}
  .point {{ font-size: .88rem; line-height: 1.7; color: #374151; padding: 2px 0 2px 12px; }}
  .footer {{ background: #f1f5f9; padding: 14px 32px; font-size: .78rem; color: #64748b; text-align: center; border-top: 1px solid #e2e8f0; }}
</style>
</head>
<body>
<div class="container">
  <div class="header">
    <div class="univ-badge">Punyashlok Ahilyadevi Holkar Solapur University</div>
    <h1>{title}</h1>
    <p>{description}</p>
  </div>
  <div class="body">
    {body}
  </div>
  <div class="footer">
    Source: Official NEP 2020 Syllabus | sus.ac.in | Academic Year 2024-25
  </div>
</div>
</body>
</html>"""


def run():
    upload_dir = '/home/password/Downloads/projects/career_bridge_project/static/uploads/syllabi/ba_sem1'
    os.makedirs(upload_dir, exist_ok=True)

    with app.app_context():
        inserted = 0
        for subj_id, info in SYLLABI.items():
            subj = Subject.query.get(subj_id)
            if not subj:
                print(f"[!] Subject {subj_id} not found")
                continue

            # Delete old Syllabus resource for this subject if any
            old = Resource.query.filter_by(subject_id=subj_id, resource_type='Syllabus').all()
            for o in old:
                for f in o.files:
                    db.session.delete(f)
                db.session.delete(o)

            # Get syllabus content
            content_text = info['content']()

            # Generate HTML file
            html_content = make_syllabus_html(info['title'], info['description'], content_text)
            safe_name = info['name'][:40].replace(' ', '_').replace('/', '_').replace('(', '').replace(')', '').replace('–', '-')
            filename = f"Syllabus_BA_Sem1_{safe_name}.html"
            filepath = os.path.join(upload_dir, filename)
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html_content)

            # Insert Resource record
            resource = Resource(
                subject_id=subj_id,
                title=info['title'],
                description=info['description'],
                resource_type='Syllabus',
                uploaded_by=1,
                created_at=datetime.utcnow()
            )
            db.session.add(resource)
            db.session.flush()

            # Insert ResourceFile record
            rel_path = f"syllabi/ba_sem1/{filename}"
            rf = ResourceFile(
                resource_id=resource.id,
                file_name=filename,
                file_path=rel_path,
                file_type='html',
                file_size=len(html_content.encode())
            )
            db.session.add(rf)
            inserted += 1
            print(f"  ✅ [{subj_id}] {info['name'][:50]}...")

        db.session.commit()
        print(f"\n✅ Done! {inserted} syllabus resources inserted for B.A. Sem 1.")
        print(f"Files saved in: {upload_dir}")


if __name__ == '__main__':
    run()
