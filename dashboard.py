
import streamlit as st
import os
from datetime import datetime
from research_agent import conduct_research

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ResearchAI | Intelligence Workspace",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

REPORT_DIR = "research_reports"
os.makedirs(REPORT_DIR, exist_ok=True)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f5f7fc;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: #101b35;
}

[data-testid="stSidebar"] * {
    color: #e5edff !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #aab9d5 !important;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
}

.brand span {
    color: #62a5ff;
}

.sidebar-tag {
    color: #91a4c5;
    font-size: 12px;
    margin-top: 5px;
}

.hero {
    background: linear-gradient(120deg, #14264c, #2458a6);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 12px 30px rgba(25, 55, 110, 0.12);
}

.hero h1 {
    color: white;
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #d7e5ff;
    font-size: 15px;
    margin-bottom: 0;
}

.section-heading {
    color: #15284c;
    font-size: 21px;
    font-weight: 750;
    margin: 15px 0 17px 0;
}

.metric-card {
    background: white;
    padding: 21px;
    border-radius: 15px;
    border: 1px solid #e6ebf3;
    min-height: 125px;
    box-shadow: 0 4px 15px rgba(20, 40, 80, 0.035);
}

.metric-label {
    color: #71809a;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #172b50;
    font-size: 28px;
    font-weight: 800;
    margin-top: 9px;
}

.metric-icon {
    font-size: 22px;
}

.info-card {
    background: white;
    padding: 23px;
    border: 1px solid #e6ebf3;
    border-radius: 15px;
    margin-bottom: 15px;
}

.info-card h3 {
    color: #1b3156;
    font-size: 17px;
}

.info-card p {
    color: #71809a;
    font-size: 13px;
}

div.stButton > button {
    background: #245bb5;
    color: white;
    border: 0;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 650;
    transition: 0.2s;
}

div.stButton > button:hover {
    background: #17468f;
    color: white;
    border: 0;
}

.stTextArea textarea {
    border-radius: 11px;
    border: 1px solid #dce4f0;
    background: white;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 20px;
}

.stTabs [data-baseweb="tab"] {
    color: #66758f;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #245bb5 !important;
}

.report-box {
    background: white;
    border: 1px solid #e6ebf3;
    padding: 22px;
    border-radius: 14px;
}

.footer {
    text-align: center;
    color: #8996aa;
    font-size: 12px;
    padding: 30px 0 10px 0;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------------- DATA FUNCTIONS ----------------

def get_reports():
    files = [
        f for f in os.listdir(REPORT_DIR)
        if f.endswith(".txt")
    ]
    return sorted(files, reverse=True)


def read_report(filename):
    path = os.path.join(REPORT_DIR, filename)

    with open(path, "r", encoding="utf-8") as file:
        return file.read()


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        '<div class="brand">Research<span>AI.</span></div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-tag">INTELLIGENCE WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### WORKSPACE")

    st.markdown("🏠  Dashboard")
    st.markdown("✍️  Research Studio")
    st.markdown("📚  Report Library")

    st.divider()

    st.markdown("### AI ENGINE")
    st.success("Google Gemini")

    st.caption("AI-powered research generation")

    st.divider()

    st.caption("PROJECT VERSION 1.0")
    st.caption("AI Research Assistant Agent")


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>Research Intelligence, Simplified.</h1>
    <p>
        Explore ideas, generate structured research reports,
        and organize your knowledge in one workspace.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- METRICS ----------------

reports = get_reports()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">📄</div>
        <div class="metric-label">TOTAL RESEARCH REPORTS</div>
        <div class="metric-value">{len(reports)}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-icon">🤖</div>
        <div class="metric-label">AI RESEARCH ENGINE</div>
        <div class="metric-value">Gemini</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">📅</div>
        <div class="metric-label">TODAY'S DATE</div>
        <div class="metric-value">{datetime.now().strftime("%d %b %Y")}</div>
    </div>
    """, unsafe_allow_html=True)


st.write("")


# ---------------- NAVIGATION TABS ----------------

tab1, tab2, tab3 = st.tabs([
    "🏠 Overview",
    "✍️ Research Studio",
    "📚 Report Library"
])


# ---------------- OVERVIEW ----------------

with tab1:

    st.markdown(
        '<div class="section-heading">Welcome to your workspace</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="info-card">
            <h3>✍️ AI Research Studio</h3>
            <p>
                Enter a research topic and generate a structured
                research report using your Gemini AI engine.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <h3>📚 Research Library</h3>
            <p>
                Access previously generated reports and
                download your saved research documents.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Recent Research Activity</div>',
        unsafe_allow_html=True
    )

    if reports:

        for filename in reports[:5]:

            with st.expander("📄 " + filename):
                content = read_report(filename)
                st.text(content)

                st.download_button(
                    "Download Report",
                    data=content,
                    file_name=filename,
                    mime="text/plain",
                    key="overview_" + filename
                )

    else:
        st.info("Your research library is empty. Generate your first report in Research Studio.")


# ---------------- RESEARCH STUDIO ----------------

with tab2:

    st.markdown(
        '<div class="section-heading">Create a new research report</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Describe your research topic below. The AI engine will generate a structured report."
    )

    with st.form("research_form"):

        topic = st.text_area(
            "Research Topic",
            placeholder="Example: Artificial Intelligence in Healthcare",
            height=110
        )

        submitted = st.form_submit_button(
            "🚀 Generate Research Report",
            use_container_width=True
        )

    if submitted:

        if not topic.strip():

            st.warning("Please enter a research topic.")

        else:

            with st.spinner("Gemini AI is researching your topic..."):

                result = conduct_research(topic.strip())

            if result.startswith("Research error:"):

                st.error(result)

            else:

                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"research_{timestamp}.txt"
                filepath = os.path.join(REPORT_DIR, filename)

                with open(filepath, "w", encoding="utf-8") as file:
                    file.write(f"Research Topic: {topic.strip()}\n\n")
                    file.write(result)

                st.session_state["latest_report"] = result
                st.session_state["latest_filename"] = filename

                st.success("Research report generated and saved successfully!")

    if "latest_report" in st.session_state:

        st.divider()

        st.markdown("### 📄 Generated Research Report")

        st.markdown(st.session_state["latest_report"])

        st.download_button(
            "⬇️ Download Research Report",
            data=st.session_state["latest_report"],
            file_name=st.session_state["latest_filename"],
            mime="text/plain",
            use_container_width=True
        )


# ---------------- REPORT LIBRARY ----------------

with tab3:

    st.markdown(
        '<div class="section-heading">Your Research Library</div>',
        unsafe_allow_html=True
    )

    st.write("Browse, read and download your saved research reports.")

    if reports:

        search = st.text_input(
            "🔍 Search reports",
            placeholder="Search by filename..."
        )

        filtered_reports = [
            filename for filename in reports
            if search.lower() in filename.lower()
        ]

        st.caption(f"{len(filtered_reports)} report(s) found")

        for filename in filtered_reports:

            with st.expander("📄 " + filename):

                content = read_report(filename)

                st.text(content)

                st.download_button(
                    "⬇️ Download Report",
                    data=content,
                    file_name=filename,
                    mime="text/plain",
                    key="library_" + filename
                )

    else:

        st.info("No saved reports available yet.")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    ResearchAI · AI Research Assistant Agent · Powered by Google Gemini
</div>
""", unsafe_allow_html=True)
