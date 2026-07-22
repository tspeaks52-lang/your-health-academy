import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Your Health Academy",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>

    /* Main Background */
    .stApp{
        background-color:#EEF7FC;
    }

    /* Sidebar */
    section[data-testid="stSidebar"]{
        background-color:#3B5F8A;
    }

    section[data-testid="stSidebar"] *{
        color:white;
    }

    /* Metric Cards */
    div[data-testid="metric-container"]{
        background:white;
        border-radius:12px;
        padding:18px;
        border:1px solid #D9EAF4;
        box-shadow:0px 2px 6px rgba(0,0,0,.08);
    }

    /* Buttons */
    .stButton>button{
        width:100%;
        border-radius:8px;
        background:#3B5F8A;
        color:white;
        border:none;
        height:45px;
        font-weight:600;
    }

    .stButton>button:hover{
        background:#547AA5;
    }

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "competencies" not in st.session_state:
    st.session_state.competencies = {}

if "trainer_scores" not in st.session_state:
    st.session_state.trainer_scores = {}

if "employee_scores" not in st.session_state:
    st.session_state.employee_scores = {}

if "trainer_comments" not in st.session_state:
    st.session_state.trainer_comments = {}

if "employee_role" not in st.session_state:
    st.session_state.employee_role = "Community Health Worker"

if "readiness" not in st.session_state:
    st.session_state.readiness = "Not Evaluated"

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Your Health Academy")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Competency Checklist",
        "Final Readiness",
        "Competency Score",
        "Manager Dashboard"
    ]
)
# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.title("Dashboard")
    st.caption("Monitor employee onboarding progress and competency readiness.")

    st.divider()

    # --------------------------------------------------
    # CALCULATIONS
    # --------------------------------------------------

    completed = list(st.session_state.competencies.values()).count("Completed")
    needs_practice = list(st.session_state.competencies.values()).count("Needs Practice")
    not_started = list(st.session_state.competencies.values()).count("Not Started")

    total = len(st.session_state.competencies)

    progress = completed / total if total > 0 else 0

    trainer_scores = list(st.session_state.trainer_scores.values())

    average_confidence = (
        round(sum(trainer_scores) / len(trainer_scores), 1)
        if trainer_scores else 0
    )

    # --------------------------------------------------
    # EMPLOYEE INFORMATION
    # --------------------------------------------------

    st.subheader("Employee Information")

    col1, col2 = st.columns(2)

    with col1:
        employee_name = st.text_input(
            "Employee Name",
            placeholder="Enter employee name"
        )

    with col2:
        st.text_input(
            "Role",
            value=st.session_state.employee_role,
            disabled=True
        )

    st.divider()

    # --------------------------------------------------
    # PERFORMANCE METRICS
    # --------------------------------------------------

    st.subheader("Performance Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Completed",
            completed
        )

    with col2:
        st.metric(
            "Needs Practice",
            needs_practice
        )

    with col3:
        st.metric(
            "Not Started",
            not_started
        )

    with col4:
        st.metric(
            "Average Confidence",
            f"{average_confidence}/5"
        )

    st.divider()

    # --------------------------------------------------
    # TRAINING PROGRESS
    # --------------------------------------------------

    st.subheader("Overall Training Progress")

    st.progress(progress)

    st.write(f"**{int(progress * 100)}% Complete**")

    st.divider()

    # --------------------------------------------------
    # FINAL READINESS
    # --------------------------------------------------

    st.subheader("Final Readiness")

    readiness = st.session_state.readiness

    if readiness == "Ready for Independent Practice":
        st.success(readiness)

    elif readiness == "Ready with Additional Coaching":
        st.warning(readiness)

    elif readiness == "Not Ready":
        st.error(readiness)

    else:
        st.info("Not Evaluated")

    st.divider()

    # --------------------------------------------------
    # TRAINING STATUS
    # --------------------------------------------------

    st.subheader("Training Status")

    if progress == 1:
        st.success("All required competencies have been completed.")

    elif progress >= 0.75:
        st.info("Employee is approaching completion.")

    elif progress >= 0.50:
        st.warning("Employee is progressing through onboarding.")

    else:
        st.error("Employee is in the early stages of training.")
    # --------------------------------------------------
# COMPETENCY CHECKLIST
# --------------------------------------------------

elif page == "Competency Checklist":

    st.title("Competency Checklist")
    st.caption("Evaluate employee competencies during onboarding.")

    st.divider()

    # -----------------------------
    # ROLE SELECTION
    # -----------------------------

    role = st.selectbox(
        "Employee Role",
        [
            "Community Health Worker",
            "Nurse",
            "Provider"
        ]
    )

    st.session_state.employee_role = role

    # -----------------------------
    # COMPETENCY LISTS
    # -----------------------------

    competencies = {

        "Community Health Worker": [
            "Check In / Check Out",
            "Full Intake",
            "Vitals",
            "RPM Setup",
            "Scheduling",
            "Documentation",
            "Provider Communication",
            "Patient Education"
        ],

        "Nurse": [
            "Medication Review",
            "Patient Assessment",
            "Vitals",
            "Care Coordination",
            "Documentation",
            "Patient Education"
        ],

        "Provider": [
            "New Patient Visit",
            "Annual Wellness Visit",
            "Treatment Planning",
            "Documentation",
            "Patient Education"
        ]
    }

    status_options = [
        "Not Started",
        "Needs Practice",
        "Completed"
    ]

    st.divider()

    # -----------------------------
    # COMPETENCY EVALUATIONS
    # -----------------------------

    for competency in competencies[role]:

        st.subheader(competency)

        status = st.selectbox(
            "Status",
            status_options,
            key=f"status_{competency}"
        )

        st.session_state.competencies[competency] = status

        # -----------------------------
        # SHOW ONLY WHEN COMPLETED
        # -----------------------------

        if status == "Completed":

            employee_score = st.slider(
                "Employee Confidence",
                1,
                5,
                3,
                key=f"employee_{competency}"
            )

            trainer_score = st.slider(
                "Trainer Confidence",
                1,
                5,
                3,
                key=f"trainer_{competency}"
            )

            comments = st.text_area(
                "Trainer Comments",
                placeholder="Enter feedback...",
                key=f"comments_{competency}"
            )

            st.session_state.employee_scores[competency] = employee_score
            st.session_state.trainer_scores[competency] = trainer_score
            st.session_state.trainer_comments[competency] = comments

        st.divider()
        # --------------------------------------------------
# FINAL READINESS
# --------------------------------------------------

elif page == "Final Readiness":

    st.title("Final Readiness")
    st.caption("Determine whether the employee is prepared for independent practice.")

    st.divider()

    readiness = st.radio(
        "Readiness Decision",
        [
            "Ready for Independent Practice",
            "Ready with Additional Coaching",
            "Not Ready"
        ]
    )

    st.session_state.readiness = readiness

    st.divider()

    strengths = st.text_area(
        "Strengths",
        placeholder="Document strengths demonstrated during training..."
    )

    improvement = st.text_area(
        "Areas for Improvement",
        placeholder="Document coaching opportunities..."
    )

    recommendation = st.text_area(
        "Trainer Recommendation",
        placeholder="Enter final recommendation..."
    )

    st.button("Submit Evaluation")


# --------------------------------------------------
# COMPETENCY SCORE
# --------------------------------------------------

elif page == "Competency Score":

    st.title("Competency Score")
    st.caption("Automatically calculated from trainer evaluations.")

    st.divider()

    trainer_scores = list(st.session_state.trainer_scores.values())

    if trainer_scores:

        average = round(sum(trainer_scores) / len(trainer_scores), 1)

    else:

        average = 0

    points = average * 20

    if points <= 25:
        level = "Beginner"

    elif points <= 50:
        level = "Developing"

    elif points <= 75:
        level = "Independent"

    else:
        level = "Advanced"

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Average Trainer Confidence",
            f"{average}/5"
        )

    with col2:
        st.metric(
            "Competency Score",
            f"{int(points)}/100"
        )

    st.divider()

    st.progress(points / 100)

    st.subheader("Competency Level")

    if level == "Advanced":
        st.success(level)

    elif level == "Independent":
        st.info(level)

    elif level == "Developing":
        st.warning(level)

    else:
        st.error(level)


# --------------------------------------------------
# MANAGER DASHBOARD
# --------------------------------------------------

elif page == "Manager Dashboard":

    st.title("Manager Dashboard")
    st.caption("Organization-wide employee onboarding overview.")

    st.divider()

    completed = list(st.session_state.competencies.values()).count("Completed")
    needs_practice = list(st.session_state.competencies.values()).count("Needs Practice")
    not_started = list(st.session_state.competencies.values()).count("Not Started")

    trainer_scores = list(st.session_state.trainer_scores.values())

    average = round(sum(trainer_scores) / len(trainer_scores), 1) if trainer_scores else 0

    points = average * 20

    if points <= 25:
        level = "Beginner"

    elif points <= 50:
        level = "Developing"

    elif points <= 75:
        level = "Independent"

    else:
        level = "Advanced"

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Employees", 1)

    with col2:
        st.metric("Completed", completed)

    with col3:
        st.metric("Needs Practice", needs_practice)

    with col4:
        st.metric("Not Started", not_started)

    st.divider()

    st.subheader("Employee Training Summary")

    dashboard = {
        "Employee": [employee_name if "employee_name" in locals() else ""],
        "Role": [st.session_state.employee_role],
        "Completed": [completed],
        "Needs Practice": [needs_practice],
        "Not Started": [not_started],
        "Average Confidence": [average],
        "Competency Level": [level],
        "Final Readiness": [st.session_state.readiness]
    }

    st.dataframe(
        dashboard,
        use_container_width=True
    )

    st.divider()

    total = completed + needs_practice + not_started

    progress = completed / total if total > 0 else 0

    st.subheader("Organization Training Progress")

    st.progress(progress)

    st.write(f"{int(progress * 100)}% Complete")