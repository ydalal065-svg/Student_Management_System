"""
CRD 4 — Student Management System (Streamlit version)
Run with:  streamlit run student_management_app.py
"""

import streamlit as st
import pandas as pd

# ────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CRD 4 — Student Management System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ────────────────────────────────────────────────────────────────
# THEME / CSS
# ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
:root{
  --violet:#7C3AED; --violet-light:#EDE9FE;
  --blue:#2563EB; --blue-light:#DBEAFE;
  --green:#059669; --green-light:#D1FAE5;
  --amber:#D97706; --amber-light:#FEF3C7;
  --rose:#E11D48; --rose-light:#FFE4E6;
}
.stApp { background:#F8F7FF; }
.main-header{
  background:linear-gradient(135deg,#1e1b4b 0%,#4338ca 40%,#7c3aed 70%,#db2777 100%);
  padding:1.4rem 1.8rem; border-radius:16px; margin-bottom:1.2rem;
  box-shadow:0 8px 32px rgba(124,58,237,.25);
}
.main-header h1{ color:#fff; font-size:1.6rem; font-weight:800; margin:0; }
.main-header p{ color:rgba(255,255,255,.75); font-size:.8rem; letter-spacing:.08em; margin-top:2px; }

.stat-card{ border-radius:14px; padding:1rem 1.1rem; text-align:left; }
.stat-card .num{ font-size:1.7rem; font-weight:800; line-height:1; }
.stat-card .lbl{ font-size:.75rem; color:#6B7280; font-weight:500; margin-top:4px; }
.sc-violet{ background:var(--violet-light); } .sc-violet .num{ color:var(--violet); }
.sc-blue{ background:var(--blue-light); } .sc-blue .num{ color:var(--blue); }
.sc-green{ background:var(--green-light); } .sc-green .num{ color:var(--green); }
.sc-rose{ background:var(--rose-light); } .sc-rose .num{ color:var(--rose); }
.sc-amber{ background:var(--amber-light); } .sc-amber .num{ color:var(--amber); }

.badge{ display:inline-block; padding:3px 10px; border-radius:99px; font-size:.72rem; font-weight:700; }
.b-dist{ background:var(--violet-light); color:var(--violet); }
.b-first{ background:var(--blue-light); color:var(--blue); }
.b-second{ background:var(--amber-light); color:var(--amber); }
.b-pass{ background:var(--green-light); color:var(--green); }
.b-fail{ background:var(--rose-light); color:var(--rose); }

section[data-testid="stSidebar"]{
  background:linear-gradient(180deg,#ffffff, #f8f7ff);
}

/* Force sidebar text to always be dark & readable, regardless of light/dark theme */
section[data-testid="stSidebar"] * {
  color:#111827 !important;
}
section[data-testid="stSidebar"] h3, section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] span {
  color:#111827 !important;
}

/* Sidebar nav buttons: full width, icon + label clearly visible, no radio dots */
section[data-testid="stSidebar"] div[data-testid="stButton"] button{
  width:100%;
  text-align:left;
  justify-content:flex-start;
  background:#ffffff !important;
  border:1.5px solid #E5E7EB !important;
  border-radius:10px !important;
  color:#111827 !important;
  font-weight:600 !important;
  font-size:14px !important;
  padding:10px 14px !important;
  margin-bottom:4px;
}
section[data-testid="stSidebar"] div[data-testid="stButton"] button p{
  color:#111827 !important;
  font-weight:600 !important;
}
section[data-testid="stSidebar"] div[data-testid="stButton"] button:hover{
  background:var(--violet-light) !important;
  border-color:#c4b5fd !important;
  color:var(--violet) !important;
}
section[data-testid="stSidebar"] div[data-testid="stButton"] button:hover p{
  color:var(--violet) !important;
}
/* Active/primary nav button (currently selected page) */
section[data-testid="stSidebar"] div[data-testid="stButton"] button[kind="primary"]{
  background:linear-gradient(135deg,#7c3aed,#4338ca) !important;
  border-color:#7c3aed !important;
  color:#ffffff !important;
  box-shadow:0 4px 14px rgba(124,58,237,.35);
}
section[data-testid="stSidebar"] div[data-testid="stButton"] button[kind="primary"] p{
  color:#ffffff !important;
}
</style>
""", unsafe_allow_html=True)

# ────────────────────────────────────────────────────────────────
# DATA / SESSION STATE
# ────────────────────────────────────────────────────────────────
COURSES = ["Computer Science", "Electronics", "Mechanical", "Civil",
           "Mathematics", "Physics", "Commerce", "Arts", "Other"]
YEARS = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
SECTIONS = ["A", "B", "C", "D"]

DEFAULT_STUDENTS = [
    dict(id=1, fn="Yogesh", ln="Kumar", roll="201", age=20,
         email="ydalal065@gmail.com", phone="9876543210",
         course="Computer Science", year="2nd Year", sec="A",
         m1=78, m2=85, m3=72, m4=90, m5=68),
    dict(id=2, fn="Jatin", ln="Malik", roll="202", age=19,
         email="jatinmalik904@gmail.com", phone="9876543211",
         course="Electronics", year="1st Year", sec="B",
         m1=92, m2=88, m3=95, m4=87, m5=91),
    dict(id=3, fn="Poorav", ln="Malik", roll="203", age=21,
         email="", phone="9876543212",
         course="Mechanical", year="3rd Year", sec="A",
         m1=55, m2=62, m3=48, m4=70, m5=58),
]

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "students" not in st.session_state:
    st.session_state.students = [s.copy() for s in DEFAULT_STUDENTS]
if "next_id" not in st.session_state:
    st.session_state.next_id = 4
if "pending_del" not in st.session_state:
    st.session_state.pending_del = None
if "editing_id" not in st.session_state:
    st.session_state.editing_id = None

ADMIN_MOBILE = "9729425532"
ADMIN_PASS = "Yogesh12"

# ────────────────────────────────────────────────────────────────
# BUSINESS LOGIC (mirrors the original JS)
# ────────────────────────────────────────────────────────────────
def get_total(s):
    return (s.get("m1") or 0) + (s.get("m2") or 0) + (s.get("m3") or 0) + (s.get("m4") or 0) + (s.get("m5") or 0)

def get_pct(s):
    return round(get_total(s) / 5)

def get_grade(pct):
    if pct >= 90: return "A+"
    if pct >= 80: return "A"
    if pct >= 70: return "B+"
    if pct >= 60: return "B"
    if pct >= 50: return "C"
    if pct >= 40: return "D"
    return "F"

def get_result(s):
    marks = [s.get(k) for k in ("m1", "m2", "m3", "m4", "m5")]
    marks = [m for m in marks if m is not None]
    if any(m < 33 for m in marks):
        return "FAIL"
    pct = get_pct(s)
    if pct >= 75: return "DISTINCTION"
    if pct >= 60: return "FIRST CLASS"
    if pct >= 50: return "SECOND CLASS"
    if pct >= 33: return "PASS"
    return "FAIL"

def result_badge_html(res):
    cls = {"DISTINCTION": "b-dist", "FIRST CLASS": "b-first",
           "SECOND CLASS": "b-second", "PASS": "b-pass", "FAIL": "b-fail"}.get(res, "b-pass")
    return f'<span class="badge {cls}">{res}</span>'

def find_student(sid):
    return next((s for s in st.session_state.students if s["id"] == sid), None)

def roll_exists(roll, exclude_id=None):
    return any(s["roll"] == roll and s["id"] != exclude_id for s in st.session_state.students)

def student_label(s):
    return f'{s["fn"]} {s["ln"]} — Roll {s["roll"]}'

# ────────────────────────────────────────────────────────────────
# LOGIN SCREEN
# ────────────────────────────────────────────────────────────────
def login_screen():
    st.markdown("""
    <div class="main-header" style="text-align:center;">
      <h1>🎓 CRD 4 Portal</h1>
      <p>ADMIN LOGIN — STUDENT MANAGEMENT SYSTEM</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        with st.form("login_form"):
            mobile = st.text_input("Mobile Number", max_chars=10, placeholder="Enter mobile number")
            password = st.text_input("Password", type="password", placeholder="Enter password")
            submitted = st.form_submit_button("🔐 Login as Admin", use_container_width=True)
            if submitted:
                if mobile.strip() == ADMIN_MOBILE and password == ADMIN_PASS:
                    st.session_state.logged_in = True
                    st.rerun()
                else:
                    st.error("⚠️ Invalid mobile number or password")
        st.caption("CRD 4 Internship Project · Academic Year 2024–25")

# ────────────────────────────────────────────────────────────────
# STATS ROW
# ────────────────────────────────────────────────────────────────
def render_stats():
    students = st.session_state.students
    total = len(students)
    courses = len({s["course"] for s in students})
    passed = sum(1 for s in students if get_result(s) != "FAIL")
    failed = total - passed
    avg = round(sum(get_pct(s) for s in students) / total) if total else 0

    tiles = [
        ("Total Students", total, "sc-violet"),
        ("Courses", courses, "sc-blue"),
        ("Passed", passed, "sc-green"),
        ("Failed", failed, "sc-rose"),
        ("Avg Marks", f"{avg}%" if total else "—", "sc-amber"),
    ]
    cols = st.columns(5)
    for col, (lbl, num, cls) in zip(cols, tiles):
        col.markdown(f"""
        <div class="stat-card {cls}">
          <div class="num">{num}</div>
          <div class="lbl">{lbl}</div>
        </div>""", unsafe_allow_html=True)

def students_to_df(students, cols_extra=True):
    rows = []
    for s in students:
        row = {
            "Name": f'{s["fn"]} {s["ln"]}',
            "Roll No.": s["roll"],
            "Course": s["course"],
            "Year": s["year"],
            "Section": s["sec"],
        }
        if cols_extra:
            row["Email"] = s.get("email") or "—"
        row["Total"] = f'{get_total(s)}/500'
        row["%"] = f'{get_pct(s)}%'
        row["Grade"] = get_grade(get_pct(s))
        row["Result"] = get_result(s)
        rows.append(row)
    return pd.DataFrame(rows)

# ────────────────────────────────────────────────────────────────
# PANEL: HOME / DASHBOARD
# ────────────────────────────────────────────────────────────────
def panel_home():
    st.subheader("🏠 Home / Dashboard")
    st.caption("Quick overview and shortcuts")

    st.write("")
    quick_items = [
        ("add", "➕", "Add Student", "Register a new student record"),
        ("update", "✏️", "Update Student", "Edit an existing student's details"),
        ("search", "🔍", "Search Student", "Find students by name, roll, course"),
        ("marks", "📊", "Marks & Result", "View grades and performance"),
        ("delete", "🗑️", "Delete Student", "Remove a student record"),
        ("all", "📋", "All Records", "See the complete database"),
    ]
    cols = st.columns(3)
    for i, (key, icon, label, desc) in enumerate(quick_items):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="stat-card sc-violet" style="margin-bottom:0.8rem;">
              <div style="font-size:1.4rem;">{icon}</div>
              <div style="font-weight:700; font-size:0.95rem; margin-top:4px;">{label}</div>
              <div class="lbl">{desc}</div>
            </div>""", unsafe_allow_html=True)
            if st.button(f"Go to {label}", key=f"home_go_{key}", use_container_width=True):
                st.session_state.page = key
                st.rerun()


    st.subheader("➕ Add New Student")
    st.caption("Fill in all student details including marks")

    with st.form("add_form", clear_on_submit=True):
        st.markdown("**Personal Information**")
        c1, c2, c3 = st.columns(3)
        fn = c1.text_input("First Name *")
        ln = c2.text_input("Last Name *")
        roll = c3.text_input("Roll Number *")
        c4, c5, c6 = st.columns(3)
        age = c4.number_input("Age", min_value=5, max_value=100, value=18)
        email = c5.text_input("Email")
        phone = c6.text_input("Phone")

        st.markdown("**Academic Details**")
        c7, c8, c9 = st.columns(3)
        course = c7.selectbox("Course / Branch *", [""] + COURSES)
        year = c8.selectbox("Year *", [""] + YEARS)
        sec = c9.selectbox("Section", SECTIONS)

        st.markdown("**Marks (out of 100 each)**")
        c10, c11, c12, c13, c14 = st.columns(5)
        m1 = c10.number_input("Subject 1", min_value=0, max_value=100, value=0)
        m2 = c11.number_input("Subject 2", min_value=0, max_value=100, value=0)
        m3 = c12.number_input("Subject 3", min_value=0, max_value=100, value=0)
        m4 = c13.number_input("Subject 4", min_value=0, max_value=100, value=0)
        m5 = c14.number_input("Subject 5", min_value=0, max_value=100, value=0)
        st.caption(f"Total marks (auto): **{m1+m2+m3+m4+m5} / 500**")

        submitted = st.form_submit_button("✅ Add Student", use_container_width=False)
        if submitted:
            if not fn or not ln or not roll or not course or not year:
                st.error("Please fill in all required fields.")
            elif roll_exists(roll):
                st.error("Roll number already exists!")
            else:
                st.session_state.students.append(dict(
                    id=st.session_state.next_id, fn=fn.strip(), ln=ln.strip(), roll=roll.strip(),
                    age=age, email=email.strip(), phone=phone.strip(),
                    course=course, year=year, sec=sec,
                    m1=m1, m2=m2, m3=m3, m4=m4, m5=m5,
                ))
                st.session_state.next_id += 1
                st.success(f"{fn} {ln} added successfully!")
                st.rerun()

# ────────────────────────────────────────────────────────────────
# PANEL: UPDATE STUDENT
# ────────────────────────────────────────────────────────────────
def panel_update():
    st.subheader("✏️ Update Student")
    st.caption("Search and edit any student record")

    q = st.text_input("Search by name or roll number…", key="upd_q")
    students = st.session_state.students
    filtered = [s for s in students if q.lower() in f'{s["fn"]} {s["ln"]} {s["roll"]}'.lower()] if q else students

    if not filtered:
        st.info("No students found.")
        return

    df = students_to_df(filtered, cols_extra=False)
    st.dataframe(df, use_container_width=True, hide_index=True)

    options = {student_label(s): s["id"] for s in filtered}
    choice = st.selectbox("Select a student to edit", list(options.keys()))
    sid = options[choice]
    s = find_student(sid)

    with st.form("edit_form"):
        st.markdown("**Personal Info**")
        c1, c2, c3 = st.columns(3)
        fn = c1.text_input("First Name", value=s["fn"])
        ln = c2.text_input("Last Name", value=s["ln"])
        roll = c3.text_input("Roll Number", value=s["roll"])
        c4, c5, c6 = st.columns(3)
        age = c4.number_input("Age", min_value=5, max_value=100, value=int(s["age"]) if str(s["age"]).isdigit() else 18)
        email = c5.text_input("Email", value=s.get("email") or "")
        phone = c6.text_input("Phone", value=s.get("phone") or "")

        st.markdown("**Academic**")
        c7, c8, c9 = st.columns(3)
        course = c7.selectbox("Course", COURSES, index=COURSES.index(s["course"]) if s["course"] in COURSES else 0)
        year = c8.selectbox("Year", YEARS, index=YEARS.index(s["year"]) if s["year"] in YEARS else 0)
        sec = c9.selectbox("Section", SECTIONS, index=SECTIONS.index(s["sec"]) if s["sec"] in SECTIONS else 0)

        st.markdown("**Marks (out of 100)**")
        c10, c11, c12, c13, c14 = st.columns(5)
        m1 = c10.number_input("Subject 1", min_value=0, max_value=100, value=int(s["m1"]))
        m2 = c11.number_input("Subject 2", min_value=0, max_value=100, value=int(s["m2"]))
        m3 = c12.number_input("Subject 3", min_value=0, max_value=100, value=int(s["m3"]))
        m4 = c13.number_input("Subject 4", min_value=0, max_value=100, value=int(s["m4"]))
        m5 = c14.number_input("Subject 5", min_value=0, max_value=100, value=int(s["m5"]))

        saved = st.form_submit_button("💾 Save Changes")
        if saved:
            if not fn or not ln or not roll:
                st.error("Please fill in required fields.")
            elif roll_exists(roll, exclude_id=sid):
                st.error("Roll number taken by another student.")
            else:
                s.update(fn=fn.strip(), ln=ln.strip(), roll=roll.strip(), age=age,
                          email=email.strip(), phone=phone.strip(), course=course,
                          year=year, sec=sec, m1=m1, m2=m2, m3=m3, m4=m4, m5=m5)
                st.success(f"{fn} {ln} updated!")
                st.rerun()

# ────────────────────────────────────────────────────────────────
# PANEL: SEARCH STUDENT
# ────────────────────────────────────────────────────────────────
def panel_search():
    st.subheader("🔍 Search Student")
    st.caption("Filter by name, roll number, course, or section")

    c1, c2, c3 = st.columns([2, 1, 1])
    q = c1.text_input("Name, roll no., email…", key="srch_q")
    course = c2.selectbox("All courses", [""] + COURSES, key="srch_course")
    year = c3.selectbox("All years", [""] + YEARS, key="srch_year")

    students = st.session_state.students
    filtered = students
    if q:
        filtered = [s for s in filtered if q.lower() in f'{s["fn"]} {s["ln"]} {s["roll"]} {s.get("email","")} {s["course"]}'.lower()]
    if course:
        filtered = [s for s in filtered if s["course"] == course]
    if year:
        filtered = [s for s in filtered if s["year"] == year]

    st.caption(f'{len(filtered)} student{"s" if len(filtered)!=1 else ""} found')

    if not filtered:
        st.info("No students found.")
        return

    df = students_to_df(filtered)
    st.dataframe(df, use_container_width=True, hide_index=True)

# ────────────────────────────────────────────────────────────────
# PANEL: MARKS & RESULT
# ────────────────────────────────────────────────────────────────
def panel_marks():
    st.subheader("📊 Marks & Result")
    st.caption("Subject-wise performance and grade card")

    students = st.session_state.students
    total = len(students)
    if total:
        pcts = [get_pct(s) for s in students]
        avg = round(sum(pcts) / total)
        distinctions = sum(1 for p in pcts if p >= 75)
        failed = sum(1 for s in students if get_result(s) == "FAIL")
        highest = max(pcts)
    else:
        avg = distinctions = failed = highest = 0

    tiles = [
        ("Class Average", f"{avg}%", "sc-violet"),
        ("Distinctions", distinctions, "sc-green"),
        ("Failed", failed, "sc-rose"),
        ("Highest Score", f"{highest}%", "sc-blue"),
    ]
    cols = st.columns(4)
    for col, (lbl, num, cls) in zip(cols, tiles):
        col.markdown(f"""
        <div class="stat-card {cls}">
          <div class="num">{num}</div>
          <div class="lbl">{lbl}</div>
        </div>""", unsafe_allow_html=True)

    st.write("")
    q = st.text_input("Search student by name or roll…", key="mrk_q")
    filtered = [s for s in students if q.lower() in f'{s["fn"]} {s["ln"]} {s["roll"]}'.lower()] if q else students

    if not filtered:
        st.info("No students found.")
        return

    rows = []
    for s in filtered:
        rows.append({
            "Name": f'{s["fn"]} {s["ln"]}',
            "Roll No.": s["roll"],
            "Sub 1": s["m1"], "Sub 2": s["m2"], "Sub 3": s["m3"], "Sub 4": s["m4"], "Sub 5": s["m5"],
            "Total": f'{get_total(s)}/500',
            "%": f'{get_pct(s)}%',
            "Grade": get_grade(get_pct(s)),
            "Result": get_result(s),
        })
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

# ────────────────────────────────────────────────────────────────
# PANEL: DELETE STUDENT
# ────────────────────────────────────────────────────────────────
def panel_delete():
    st.subheader("🗑️ Delete Student")
    st.caption("Permanently remove a student record")

    q = st.text_input("Search by name or roll number…", key="del_q")
    students = st.session_state.students
    filtered = [s for s in students if q.lower() in f'{s["fn"]} {s["ln"]} {s["roll"]}'.lower()] if q else students

    if not filtered:
        st.info("No students found.")
        return

    df = students_to_df(filtered, cols_extra=False)
    st.dataframe(df, use_container_width=True, hide_index=True)

    options = {student_label(s): s["id"] for s in filtered}
    choice = st.selectbox("Select a student to remove", list(options.keys()))
    sid = options[choice]
    s = find_student(sid)

    if st.session_state.pending_del != sid:
        if st.button("🗑️ Remove Student", type="primary"):
            st.session_state.pending_del = sid
            st.rerun()
    else:
        st.warning(f'⚠️ Remove **{s["fn"]} {s["ln"]}** ({s["roll"]})? This cannot be undone.')
        c1, c2 = st.columns(2)
        if c1.button("✅ Yes, Remove", type="primary"):
            st.session_state.students = [x for x in st.session_state.students if x["id"] != sid]
            st.session_state.pending_del = None
            st.success(f'{s["fn"]} {s["ln"]} removed.')
            st.rerun()
        if c2.button("Cancel"):
            st.session_state.pending_del = None
            st.rerun()

# ────────────────────────────────────────────────────────────────
# PANEL: ALL RECORDS
# ────────────────────────────────────────────────────────────────
def panel_all():
    st.subheader("📋 All Student Records")
    st.caption("Complete database view")

    q = st.text_input("Filter records…", key="all_q")
    students = st.session_state.students
    filtered = [s for s in students if q.lower() in f'{s["fn"]} {s["ln"]} {s["roll"]} {s.get("email","")} {s["course"]}'.lower()] if q else students

    if not filtered:
        st.info("No students found.")
        return

    df = students_to_df(filtered)
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.download_button(
        "⬇️ Download as CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="student_records.csv",
        mime="text/csv",
    )

# ────────────────────────────────────────────────────────────────
# MAIN APP
# ────────────────────────────────────────────────────────────────
def main_app():
    st.markdown("""
    <div class="main-header">
      <h1>🎓 CRD 4 — Student Management System</h1>
      <p>COMPLETE ACADEMIC RECORD & DATA MANAGEMENT</p>
    </div>
    """, unsafe_allow_html=True)

    NAV_ITEMS = [
        ("home", "🏠", "Home / Dashboard"),
        ("add", "➕", "Add Student"),
        ("update", "✏️", "Update Student"),
        ("search", "🔍", "Search Student"),
        ("marks", "📊", "Marks & Result"),
        ("delete", "🗑️", "Delete Student"),
        ("all", "📋", "All Records"),
    ]
    if "page" not in st.session_state:
        st.session_state.page = "home"

    with st.sidebar:
        st.markdown("### 🏦 CRD 4 Portal")
        st.caption("Academic Year 2024–25")
        st.write("")
        for key, icon, label in NAV_ITEMS:
            is_active = st.session_state.page == key
            if st.button(
                f"{icon}  {label}",
                key=f"nav_{key}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
            ):
                st.session_state.page = key
                st.rerun()
        st.divider()
        st.caption(f'Total records: **{len(st.session_state.students)}**')
        st.caption("v1.0 · CRD 4 Internship Build")
        if st.button("🚪  Log out", use_container_width=True):
            st.session_state.logged_in = False
            st.rerun()

    page = st.session_state.page

    render_stats()
    st.write("")

    if page == "home":
        panel_home()
    elif page == "add":
        panel_add()
    elif page == "update":
        panel_update()
    elif page == "search":
        panel_search()
    elif page == "marks":
        panel_marks()
    elif page == "delete":
        panel_delete()
    elif page == "all":
        panel_all()

    st.divider()
    st.caption("**CRD 4 — Student Management System** · Built as Internship Project · Academic Year 2024–25")

# ────────────────────────────────────────────────────────────────
# ENTRY POINT
# ────────────────────────────────────────────────────────────────
if st.session_state.logged_in:
    main_app()
else:
    login_screen()