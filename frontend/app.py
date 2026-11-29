import html
from datetime import datetime

import streamlit as st

import api
from report import build_report
from styles import CSS

BRAND = "Vitalis"  # rename to whatever you like
esc = html.escape

st.set_page_config(
    page_title=f"{BRAND} | Clinical risk assistant", page_icon="🩺", layout="wide"
)
st.markdown(CSS, unsafe_allow_html=True)

DEFAULTS = {
    "token": None, "user": None, "patient": None,
    "diabetes_result": None, "tumor_result": None, "flash": None,
}
for key, value in DEFAULTS.items():
    st.session_state.setdefault(key, value)

DIABETES_NOTE = (
    "This report is decision support, not a diagnosis. It comes from a statistical model "
    "and should be read alongside lab results and clinical judgement."
)
TUMOR_NOTE = (
    "This is a screening aid built for learning. A radiologist must review every scan "
    "before any clinical decision is made."
)


# ---------------------------------------------------------------- helpers
def sign_out(message=None):
    for key, value in DEFAULTS.items():
        st.session_state[key] = value
    st.session_state["flash"] = message


def safe(fn, *args, **kwargs):
    """Run an API call and show a friendly message instead of a traceback."""
    try:
        return fn(*args, **kwargs)
    except api.ApiError as error:
        if error.status == 401 and st.session_state.token:
            sign_out("Your session expired. Please sign in again.")
            st.rerun()
        st.error(str(error))
        return None


def fmt_time(value):
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).strftime("%d %b %Y, %H:%M")
    except (ValueError, AttributeError):
        return str(value)


def result_card(tone, label, big, sub, message):
    st.markdown(
        f'<div class="result {tone}"><div class="label">{esc(label)}</div>'
        f'<div class="big">{esc(big)}</div><div class="sub2">{esc(sub)}</div>'
        f"<p>{esc(message)}</p></div>",
        unsafe_allow_html=True,
    )


def hero(text, small, art_height=250):
    return (
        f'<div class="hero"><div class="hero-art" style="height:{art_height}px"></div>'
        f'<div class="hero-quote"><span class="qm open">&ldquo;</span>'
        f'<span class="qm close">&rdquo;</span><p>{esc(text)}</p>'
        f'<span class="small">{esc(small)}</span></div></div>'
    )


def tiles_panel():
    return (
        '<div class="panel"><div class="tiles">'
        '<div class="tile t1"><span>Diabetes<br>check</span></div>'
        '<div class="tile t2"><span>MRI<br>scan</span></div>'
        '<div class="tile t3"><span>Patient<br>history</span></div>'
        '<div class="tile t4"><span>PDF<br>reports</span></div>'
        '</div><div class="panel-link">OPEN A PATIENT BELOW &rsaquo;</div></div>'
    )


# ------------------------------------------------------------------ login
def login_view():
    left, right = st.columns([1.15, 1], gap="large")

    with left:
        st.markdown(f'<div class="brand-lg">{BRAND}</div>', unsafe_allow_html=True)
        st.markdown(
            hero(
                "Quick risk checks for diabetes and brain MRI scans, "
                "with every result saved to the patient's own record.",
                "Diabetes risk · MRI screening · PDF reports",
            ),
            unsafe_allow_html=True,
        )

    with right:
        st.markdown('<div style="height:3.4rem"></div>', unsafe_allow_html=True)
        if st.session_state.flash:
            st.info(st.session_state.flash)
            st.session_state.flash = None

        tab_in, tab_up = st.tabs(["Sign in", "Create account"])

        with tab_in:
            with st.form("signin"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Sign in", type="primary")
            if submitted:
                if not username or not password:
                    st.warning("Enter your username and password.")
                else:
                    token = safe(api.login, username.strip(), password)
                    if token:
                        user = safe(api.me, token)
                        if user:
                            st.session_state.token = token
                            st.session_state.user = user
                            st.rerun()

        with tab_up:
            with st.form("signup"):
                new_user = st.text_input("Choose a username", help="At least 3 characters")
                new_pass = st.text_input("Choose a password", type="password", help="8 to 72 characters")
                confirm = st.text_input("Confirm password", type="password")
                created = st.form_submit_button("Create account", type="primary")
            st.caption("On a fresh install, the very first account becomes the admin.")
            if created:
                if new_pass != confirm:
                    st.warning("The two passwords don't match.")
                elif safe(api.register, new_user.strip(), new_pass):
                    token = safe(api.login, new_user.strip(), new_pass)
                    user = safe(api.me, token) if token else None
                    if user:
                        st.session_state.token = token
                        st.session_state.user = user
                        st.rerun()


# ----------------------------------------------------------------- header
def header():
    user = st.session_state.user
    left, right = st.columns([3, 2])
    with left:
        st.markdown(f'<div class="brand">{BRAND}</div>', unsafe_allow_html=True)
    with right:
        who, button = st.columns([2.2, 1])
        who.markdown(
            f'<div class="who">{esc(user["username"])}'
            f'<span class="chip">{esc(user["role"])}</span></div>',
            unsafe_allow_html=True,
        )
        if button.button("Sign out", key="signout"):
            sign_out()
            st.rerun()
    st.markdown('<hr class="rule">', unsafe_allow_html=True)


# --------------------------------------------------------------- patients
def patients_view():
    token = st.session_state.token
    user = st.session_state.user

    patients = safe(api.list_patients, token) or []
    count = len(patients)

    left, right = st.columns([1.15, 1], gap="large")
    with left:
        plural = "patient" if count == 1 else "patients"
        st.markdown(
            hero(
                f"Welcome back, {user['username']}. You have {count} {plural} on record.",
                "Pick a patient to run a check",
                art_height=170,
            ),
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(tiles_panel(), unsafe_allow_html=True)

    st.markdown("<h1 style='margin-top:1.8rem'>Patients</h1>", unsafe_allow_html=True)
    st.markdown(
        '<p class="sub">Open a patient to run a check or review past results.</p>',
        unsafe_allow_html=True,
    )

    with st.expander("Add a patient"):
        with st.form("new_patient", clear_on_submit=True):
            c1, c2 = st.columns([3, 1])
            name = c1.text_input("Full name")
            age = c2.number_input("Age", 0, 120, 30)
            add = st.form_submit_button("Add patient", type="primary")
        if add:
            if not name.strip():
                st.warning("Please enter the patient's name.")
            else:
                patient = safe(api.create_patient, token, name.strip(), int(age))
                if patient:
                    st.session_state.patient = patient
                    st.session_state.diabetes_result = None
                    st.session_state.tumor_result = None
                    st.rerun()

    query = st.text_input(
        "Search", placeholder="Search by name", label_visibility="collapsed"
    ).strip().lower()
    shown = [p for p in patients if query in p["name"].lower()]

    if not patients:
        st.info("No patients yet. Add your first one above.")
        return
    if not shown:
        st.info("No patients match that search.")
        return

    for patient in shown:
        c1, c2 = st.columns([6, 1])
        sub = f"Age {patient['age']} · Patient #{patient['id']}"
        if user["role"] == "admin":
            sub += f" · Doctor #{patient['doctor_id']}"
        c1.markdown(
            f'<div class="prow"><div class="pname">{esc(patient["name"])}</div>'
            f'<div class="psub">{esc(sub)}</div></div>',
            unsafe_allow_html=True,
        )
        if c2.button("Open", key=f"open_{patient['id']}"):
            st.session_state.patient = patient
            st.session_state.diabetes_result = None
            st.session_state.tumor_result = None
            st.rerun()


# ---------------------------------------------------------------- patient
VITAL_LABELS = {
    "Pregnancies": "Pregnancies",
    "Glucose": "Glucose (mg/dL)",
    "BloodPressure": "Blood pressure (mmHg)",
    "SkinThickness": "Skin thickness (mm)",
    "Insulin": "Insulin (µU/mL)",
    "BMI": "BMI",
    "DiabetesPedigreeFunction": "Pedigree function",
    "Age": "Age",
}


def show_diabetes_result(patient, stored):
    result = stored["result"]
    risk = result["risk_confidence"]
    if result["prediction"] == 1:
        result_card(
            "high", "Higher risk", f"{risk:.1f}%", "estimated likelihood of diabetes",
            "These numbers point toward a higher diabetes risk. "
            "Worth confirming with lab work and a clinical review.",
        )
        headline = "Higher risk"
    else:
        result_card(
            "low", "Lower risk", f"{risk:.1f}%", "estimated likelihood of diabetes",
            "Nothing in these numbers points to a high diabetes risk. "
            "Keep an eye on the trend at the next visit.",
        )
        headline = "Lower risk"
    st.progress(min(max(risk / 100, 0.0), 1.0))

    pdf = build_report(
        BRAND, patient, "Diabetes risk check", headline,
        f"Estimated likelihood: {risk:.1f}%",
        [(VITAL_LABELS[k], v) for k, v in stored["vitals"].items()],
        DIABETES_NOTE,
    )
    st.download_button(
        "Download report (PDF)", data=pdf,
        file_name=f"diabetes_report_patient_{patient['id']}.pdf", mime="application/pdf",
    )


def show_tumor_result(patient, stored):
    result = stored["result"]
    label, confidence = result["result"], result["confidence"]
    if label == "No Tumor":
        result_card(
            "low", "Scan reading", "No tumor detected", f"model confidence {confidence:.1f}%",
            "The model did not find signs of a tumor in this scan.",
        )
        headline = "No tumor detected"
    else:
        result_card(
            "high", "Scan reading", f"Possible {label.replace(' Tumor', '').lower()}",
            f"model confidence {confidence:.1f}%",
            "The model sees features that resemble this tumor type. "
            "Please have a radiologist review the scan.",
        )
        headline = f"Possible {label}"
    st.markdown(f'<p class="note">{esc(TUMOR_NOTE)}</p>', unsafe_allow_html=True)

    pdf = build_report(
        BRAND, patient, "Brain MRI check", headline,
        f"Model confidence: {confidence:.1f}%",
        [("Scan file", stored["filename"]), ("Model reading", label)],
        TUMOR_NOTE,
    )
    st.download_button(
        "Download report (PDF)", data=pdf,
        file_name=f"mri_report_patient_{patient['id']}.pdf", mime="application/pdf",
    )


def patient_view():
    token = st.session_state.token
    patient = st.session_state.patient

    if st.button("← All patients"):
        st.session_state.patient = None
        st.session_state.diabetes_result = None
        st.session_state.tumor_result = None
        st.rerun()

    st.markdown(f"<h1>{esc(patient['name'])}</h1>", unsafe_allow_html=True)
    st.markdown(
        f'<p class="sub">Age {patient["age"]} · Patient #{patient["id"]}</p>',
        unsafe_allow_html=True,
    )

    tab_d, tab_m, tab_h = st.tabs(["Diabetes check", "MRI scan", "History"])

    # ---- Diabetes
    with tab_d:
        with st.form("diabetes_form"):
            st.markdown("<h3>Patient vitals</h3>", unsafe_allow_html=True)
            c1, c2, c3, c4 = st.columns(4)
            pregnancies = c1.number_input(VITAL_LABELS["Pregnancies"], 0, 20, 1)
            glucose = c2.number_input(VITAL_LABELS["Glucose"], 0, 250, 120)
            pressure = c3.number_input(VITAL_LABELS["BloodPressure"], 0, 150, 70)
            skin = c4.number_input(VITAL_LABELS["SkinThickness"], 0, 100, 20)
            c5, c6, c7, c8 = st.columns(4)
            insulin = c5.number_input(VITAL_LABELS["Insulin"], 0, 900, 79)
            bmi = c6.number_input(VITAL_LABELS["BMI"], 0.0, 70.0, 25.0, step=0.1)
            pedigree = c7.number_input(VITAL_LABELS["DiabetesPedigreeFunction"], 0.0, 3.0, 0.5, step=0.01)
            age = c8.number_input(VITAL_LABELS["Age"], 21, 120, max(21, min(patient["age"], 120)))
            run = st.form_submit_button("Run check", type="primary")
        st.caption("The model was trained on adults aged 21 and over.")

        if run:
            vitals = {
                "Pregnancies": int(pregnancies), "Glucose": float(glucose),
                "BloodPressure": float(pressure), "SkinThickness": float(skin),
                "Insulin": float(insulin), "BMI": float(bmi),
                "DiabetesPedigreeFunction": float(pedigree), "Age": int(age),
            }
            with st.spinner("Checking the numbers..."):
                result = safe(api.predict_diabetes, token, patient["id"], vitals)
            if result:
                st.session_state.diabetes_result = {
                    "patient_id": patient["id"], "vitals": vitals, "result": result,
                }

        stored = st.session_state.diabetes_result
        if stored and stored["patient_id"] == patient["id"]:
            show_diabetes_result(patient, stored)

    # ---- MRI
    with tab_m:
        st.markdown("<h3>Upload an MRI scan</h3>", unsafe_allow_html=True)
        file = st.file_uploader(
            "MRI image", type=["jpg", "jpeg", "png"], label_visibility="collapsed"
        )
        if file is None:
            st.caption("JPG or PNG. The result is saved to this patient's history.")
        else:
            col_img, col_res = st.columns(2)
            with col_img:
                st.image(file, caption=file.name)
            with col_res:
                analyze = st.button("Analyze scan", type="primary")
                if analyze:
                    with st.spinner("Reading the scan..."):
                        result = safe(
                            api.predict_tumor, token, patient["id"],
                            file.name, file.getvalue(), file.type,
                        )
                    if result:
                        st.session_state.tumor_result = {
                            "patient_id": patient["id"], "filename": file.name, "result": result,
                        }
                stored = st.session_state.tumor_result
                if stored and stored["patient_id"] == patient["id"] and stored["filename"] == file.name:
                    show_tumor_result(patient, stored)

    # ---- History
    with tab_h:
        rows = safe(api.history, token, patient["id"])
        if rows is not None:
            if not rows:
                st.info("No checks saved for this patient yet.")
            else:
                body = ""
                for row in rows:
                    kind = "Diabetes" if row["model_type"] == "diabetes" else "MRI scan"
                    body += (
                        f"<tr><td>{esc(fmt_time(row['created_at']))}</td>"
                        f"<td>{kind}</td><td>{esc(row['result'])}</td>"
                        f"<td>{row['confidence']:.1f}%</td></tr>"
                    )
                st.markdown(
                    '<div class="history-wrap"><table class="history"><tr><th>When (UTC)</th>'
                    f"<th>Check</th><th>Result</th><th>Confidence</th></tr>{body}</table></div>",
                    unsafe_allow_html=True,
                )


# ---------------------------------------------------------------- routing
if not st.session_state.token:
    login_view()
else:
    header()
    if st.session_state.patient:
        patient_view()
    else:
        patients_view()