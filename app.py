
import hmac
import streamlit as st
import plotly.express as px

from hindsight_service import (
    store_incident,
    recall_incidents,
    analyze_incident,
    analyze_risk,
    store_feedback
)

from database import (
    init_db,
    save_incident,
    get_incidents,
    save_feedback,
    get_feedback
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Postmortem Ghost",
    page_icon="👻",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()

# ==========================================
# PROFESSIONAL UI STYLING
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #080D19;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #26334A;
}

[data-testid="stMetric"] {
    background-color: #111827;
    border: 1px solid #26334A;
    border-top: 3px solid #818CF8;
    border-radius: 14px;
    padding: 20px;
}

[data-testid="stMetricValue"] {
    color: #A5B4FC;
    font-size: 34px;
    font-weight: 700;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(
        135deg, #6366F1, #7C3AED
    );
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    padding: 10px 20px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #4F46E5;
    color: white;
}

[data-testid="stForm"] {
    background-color: #111827;
    border: 1px solid #26334A;
    border-radius: 14px;
    padding: 24px;
}

[data-testid="stSidebar"] .stRadio label {
    padding: 7px;
    border-radius: 8px;
}

[data-testid="stSidebar"] .stRadio label:hover {
    background-color: #1E293B;
}

h1, h2, h3 {
    letter-spacing: -0.5px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #26334A;
    border-radius: 10px;
}

.hero {
    background: linear-gradient(
        120deg, #111827, #1E1B4B
    );
    border: 1px solid #312E81;
    border-radius: 16px;
    padding: 26px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #F1F5F9;
    margin: 0;
    font-size: 36px;
}

.hero p {
    color: #A5B4FC;
    margin-top: 8px;
    margin-bottom: 0;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# ADMIN AUTHENTICATION
# ==========================================

if "admin_authenticated" not in st.session_state:
    st.session_state.admin_authenticated = False


def authenticate_admin():
    password = st.session_state.pop("admin_password_input", "")
    try:
        expected = st.secrets["ADMIN_PASSWORD"]
    except (KeyError, FileNotFoundError):
        st.session_state.admin_login_error = "Admin access is not configured."
        return

    if isinstance(expected, str) and expected and hmac.compare_digest(
        password.encode("utf-8"), expected.encode("utf-8")
    ):
        st.session_state.admin_authenticated = True
        st.session_state.admin_login_error = ""
    else:
        st.session_state.admin_login_error = "Incorrect admin password."


def logout_admin():
    st.session_state.admin_authenticated = False
    st.session_state.admin_login_error = ""


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 👻 Postmortem Ghost")

    st.caption("ENGINEERING INTELLIGENCE")

    st.divider()

    st.caption("WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Submit Incident",
            "AI Investigator",
            "Risk Analysis",
            "Feedback"
        ],
        format_func=lambda name: {
            "Dashboard": "📊  Dashboard",
            "Submit Incident": "📝  Submit Incident",
            "AI Investigator": "🧠  AI Investigator",
            "Risk Analysis": "🛡️  Risk Analysis",
            "Feedback": "💬  Feedback"
        }[name],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("ACCESS CONTROL")

    if st.session_state.admin_authenticated:
        st.success("Admin mode")
        st.button("Logout", on_click=logout_admin)
    else:
        st.info("Guest mode — read only")
        with st.form("admin_login_form"):
            st.text_input("Admin password", type="password", key="admin_password_input")
            st.form_submit_button("Admin Login", on_click=authenticate_admin)
        if st.session_state.get("admin_login_error"):
            st.error(st.session_state.admin_login_error)

    st.divider()

    st.caption("TECHNOLOGY STACK")

    st.markdown("🧠 Hindsight Cloud")
    st.markdown("🗄️ Supabase PostgreSQL")
    st.markdown("⚡ Streamlit")

    st.divider()

    st.caption("Postmortem Ghost v1.0")
    st.caption("Engineering Intelligence Prototype")


# ==========================================
# APPLICATION HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>👻 Postmortem Ghost</h1>
    <p>Remember failures. Investigate incidents.
    Prevent recurrence.</p>
</div>
""", unsafe_allow_html=True)


# Enforce access before any protected page code runs.
if page != "Dashboard" and not st.session_state.admin_authenticated:
    st.warning("This feature requires admin access. Log in using the sidebar.")
    st.stop()


# ==========================================
# 1. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.header("Engineering Overview")

    st.caption(
        "Monitor incident history, service reliability "
        "and engineering outcomes."
    )

    incidents = get_incidents()
    feedback = get_feedback()

    total = len(incidents)

    critical = len(
        incidents[incidents["severity"] == "Critical"]
    )

    services = incidents["service"].nunique()

    documented_fixes = (
        incidents["resolution"]
        .fillna("")
        .str.strip()
        .ne("")
        .sum()
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("📋 Total Incidents", total)
    c2.metric("🚨 Critical Incidents", critical)
    c3.metric("🖥️ Affected Services", services)
    c4.metric("✅ Documented Fixes", documented_fixes)

    st.divider()

    if not incidents.empty:

        c1, c2 = st.columns(2)

        with c1:

            with st.container(border=True):

                st.subheader("Severity Distribution")

                severity_data = (
                    incidents["severity"]
                    .value_counts()
                    .reset_index()
                )

                severity_data.columns = [
                    "Severity", "Count"
                ]

                fig = px.pie(
                    severity_data,
                    names="Severity",
                    values="Count",
                    hole=0.65,
                    color="Severity",
                    color_discrete_map={
                        "Critical": "#EF4444",
                        "High": "#F97316",
                        "Medium": "#EAB308",
                        "Low": "#22C55E"
                    }
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    height=330,
                    margin=dict(
                        l=15, r=15, t=20, b=20
                    ),
                    annotations=[
                        dict(
                            text=str(total),
                            x=0.5,
                            y=0.5,
                            font_size=30,
                            showarrow=False
                        )
                    ]
                )

                st.plotly_chart(
                    fig,
                    width="stretch"
                )

        with c2:

            with st.container(border=True):

                st.subheader("Incidents by Service")

                service_data = (
                    incidents["service"]
                    .value_counts()
                    .reset_index()
                )

                service_data.columns = [
                    "Service", "Count"
                ]

                fig = px.bar(
                    service_data,
                    x="Count",
                    y="Service",
                    orientation="h",
                    text="Count",
                    color_discrete_sequence=[
                        "#818CF8"
                    ]
                )

                fig.update_layout(
                    template="plotly_dark",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    height=330,
                    margin=dict(
                        l=15, r=25, t=20, b=20
                    ),
                    showlegend=False
                )

                fig.update_xaxes(dtick=1)

                st.plotly_chart(
                    fig,
                    width="stretch"
                )

        st.divider()

        st.subheader("Recent Incidents")

        selected_severity = st.selectbox(
            "Filter by severity",
            ["All", "Critical", "High", "Medium", "Low"]
        )

        filtered = incidents

        if selected_severity != "All":

            filtered = incidents[
                incidents["severity"] == selected_severity
            ]

        display_data = filtered[
            [
                "title",
                "service",
                "severity",
                "root_cause",
                "resolution",
                "created_at"
            ]
        ].rename(columns={
            "title": "Incident",
            "service": "Service",
            "severity": "Severity",
            "root_cause": "Root Cause",
            "resolution": "Resolution",
            "created_at": "Recorded At"
        })

        st.dataframe(
            display_data,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "⬇ Download Incident Report",
            data=display_data.to_csv(index=False),
            file_name="incident_report.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No incidents recorded in Supabase yet. "
            "Submit an incident to populate the dashboard."
        )

    st.divider()

    st.subheader("Recommendation Intelligence")

    total_feedback = len(feedback)

    useful = len(
        feedback[feedback["rating"] == "Useful"]
    )

    fixes_worked = len(
        feedback[feedback["outcome"] == "Fix Worked"]
    )

    usefulness = (
        useful / total_feedback * 100
        if total_feedback else 0
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("💬 Total Feedback", total_feedback)

    c2.metric(
        "Useful Ratings",
        f"{usefulness:.1f}%" if total_feedback else "N/A"
    )

    c3.metric(
        "Reported Successful Fixes",
        fixes_worked
    )

    if not feedback.empty:

        st.subheader("Recent Engineer Feedback")

        st.dataframe(
            feedback.drop(columns=["id"]),
            width="stretch",
            hide_index=True
        )


# ==========================================
# 2. INCIDENT SUBMISSION
# ==========================================

elif page == "Submit Incident":

    st.header("📝 Submit an Incident")

    st.caption(
        "Capture engineering failures and preserve "
        "knowledge for future investigations."
    )

    with st.form("incident_form"):

        title = st.text_input("Incident Title")

        c1, c2 = st.columns(2)

        service = c1.text_input("Affected Service")

        severity = c2.selectbox(
            "Severity",
            ["Low", "Medium", "High", "Critical"]
        )

        description = st.text_area(
            "Incident Description",
            height=120
        )

        root_cause = st.text_area("Root Cause")

        failed_fixes = st.text_area("Failed Fixes")

        resolution = st.text_area(
            "Successful Resolution"
        )

        submitted = st.form_submit_button(
            "Store Incident in Memory"
        )

        if submitted:

            if (
                not title.strip()
                or not service.strip()
                or not description.strip()
            ):

                st.warning(
                    "Enter the title, service and description."
                )

            else:

                incident = f"""
                Incident: {title}
                Service: {service}
                Severity: {severity}
                Description: {description}
                Root Cause: {root_cause}
                Failed Fixes: {failed_fixes}
                Resolution: {resolution}
                """

                hindsight_saved = False

                try:

                    with st.spinner("Storing incident..."):

                        store_incident(incident)
                        hindsight_saved = True

                        save_incident(
                            title.strip(),
                            service.strip(),
                            severity,
                            description,
                            root_cause,
                            failed_fixes,
                            resolution
                        )

                    st.success(
                        "Incident successfully stored "
                        "in Hindsight and Supabase!"
                    )

                except Exception as e:

                    if hindsight_saved:

                        st.error(
                            "Hindsight storage succeeded, "
                            "but Supabase storage failed. "
                            "Do not resubmit blindly."
                        )

                    else:

                        st.error("Incident storage failed.")

                    st.error(str(e))


# ==========================================
# 3. AI INVESTIGATOR
# ==========================================

elif page == "AI Investigator":

    st.header("🧠 AI Incident Investigator")

    st.caption(
        "Investigate engineering failures using "
        "historical memories and AI reasoning."
    )

    query = st.text_area(
        "Describe the issue",
        placeholder=(
            "Example: Users are experiencing "
            "authentication timeouts."
        ),
        height=180
    )

    if st.button("Investigate Incident"):

        if not query.strip():

            st.warning("Please describe the issue.")

        else:

            try:

                with st.spinner(
                    "Retrieving historical memories..."
                ):

                    memories = recall_incidents(query)

                if memories.results:

                    with st.spinner(
                        "Generating AI analysis..."
                    ):

                        analysis = analyze_incident(query)

                    with st.container(border=True):

                        st.subheader("AI Incident Analysis")

                        st.markdown(analysis.text)

                        st.caption(
                            "AI-generated analysis. "
                            "Verify recommendations "
                            "before applying them."
                        )

                    st.divider()

                    st.subheader(
                        "Historical Incident Memories"
                    )

                    st.success(
                        f"Found {len(memories.results)} "
                        "relevant memories."
                    )

                    for index, memory in enumerate(
                        memories.results, 1
                    ):

                        with st.expander(
                            f"Historical Memory {index}"
                        ):

                            st.write(memory.text)

                else:

                    st.info(
                        "No relevant historical "
                        "memories found."
                    )

            except Exception as e:

                st.error(f"Investigation failed: {e}")


# ==========================================
# 4. RISK ANALYSIS
# ==========================================

elif page == "Risk Analysis":

    st.header("🛡️ Deployment Risk Analysis")

    st.caption(
        "Identify potential deployment risks "
        "using historical engineering incidents."
    )

    service = st.text_input(
        "Affected Service",
        placeholder="Example: Authentication Service"
    )

    changes = st.text_area(
        "Proposed Code Changes",
        placeholder=(
            "Paste a pull request description "
            "or proposed code changes."
        ),
        height=220
    )

    if st.button("Analyze Deployment Risk"):

        if not service.strip() or not changes.strip():

            st.warning("Please complete both fields.")

        else:

            try:

                with st.spinner(
                    "Analyzing historical risks..."
                ):

                    result = analyze_risk(
                        service,
                        changes
                    )

                with st.container(border=True):

                    st.subheader("Risk Assessment Report")

                    st.markdown(result.text)

                    st.caption(
                        "AI-generated risk assessment. "
                        "Engineering review is required "
                        "before deployment."
                    )

            except Exception as e:

                st.error(f"Risk analysis failed: {e}")


# ==========================================
# 5. FEEDBACK AND LEARNING
# ==========================================

elif page == "Feedback":

    st.header("💬 Feedback and Learning")

    st.caption(
        "Preserve engineer evaluations and "
        "reported troubleshooting outcomes."
    )

    with st.form("feedback_form"):

        service = st.text_input("Affected Service")

        recommendation = st.text_area(
            "AI Recommendation",
            height=120
        )

        c1, c2 = st.columns(2)

        rating = c1.selectbox(
            "Recommendation Rating",
            [
                "Useful",
                "Not Useful",
                "Partially Useful",
                "Incorrect"
            ]
        )

        outcome = c2.selectbox(
            "Observed Outcome",
            [
                "Not Tested Yet",
                "Fix Worked",
                "Fix Failed",
                "Partially Resolved"
            ]
        )

        comments = st.text_area(
            "Additional Comments"
        )

        submitted = st.form_submit_button(
            "Submit Feedback"
        )

        if submitted:

            if (
                not service.strip()
                or not recommendation.strip()
            ):

                st.warning(
                    "Enter the service and recommendation."
                )

            else:

                hindsight_saved = False

                try:

                    with st.spinner("Storing feedback..."):

                        store_feedback(
                            service,
                            recommendation,
                            rating,
                            outcome,
                            comments
                        )

                        hindsight_saved = True

                        save_feedback(
                            service.strip(),
                            recommendation,
                            rating,
                            outcome,
                            comments
                        )

                    st.success(
                        "Feedback successfully stored "
                        "in Hindsight and Supabase!"
                    )

                except Exception as e:

                    if hindsight_saved:

                        st.error(
                            "Hindsight storage succeeded, "
                            "but Supabase storage failed. "
                            "Do not resubmit blindly."
                        )

                    else:

                        st.error("Feedback submission failed.")

                    st.error(str(e))


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Postmortem Ghost v1.0 | "
    "Powered by Hindsight, Supabase and Streamlit"
)
