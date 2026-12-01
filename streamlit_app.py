import os
import streamlit as st
import requests
import html
from io import BytesIO


# FastAPI backend URL. Keep the FastAPI server running while using Streamlit.
def get_api_url():
    if os.getenv("API_URL"):
        return os.getenv("API_URL")
    try:
        return st.secrets["API_URL"]
    except Exception:
        return "http://127.0.0.1:8000/api/v1/analyze"


# Uses Streamlit Cloud Secrets when deployed, or localhost when running locally.
API_URL = get_api_url()


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="CareerAI | Resume Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

.stApp {
    background: #080d1a;
    color: #f1f5f9;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem !important;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: #080d1a;
}

/* HEADER */

.topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    min-height: 65px;
    padding: 12px 0 20px;
}

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 28px;
    font-weight: 700;
    color: white;
}

.brand-ai, .brand-icon {
    color: #a78bfa;
}

.brand-icon {
    margin-right: 8px;
}

.nav-note {
    color: #94a3b8;
    font-size: 13px;
    text-align: right;
}

/* HERO */

.hero {
    padding: 65px 10px 55px;
    text-align: center;
}

.hero-badge {
    display: inline-block;
    background: rgba(139,92,246,.13);
    color: #c4b5fd;
    border: 1px solid rgba(139,92,246,.3);
    border-radius: 30px;
    padding: 9px 18px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 22px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(36px, 6vw, 65px);
    line-height: 1.15;
    font-weight: 700;
    color: white;
}

.gradient {
    background: linear-gradient(90deg,#a78bfa,#67e8f9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-description {
    color: #a5b4c9;
    max-width: 680px;
    margin: 20px auto 0;
    font-size: 15px;
    line-height: 1.9;
}

/* SECTION HEADINGS */

.section-heading {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 22px;
    font-weight: 600;
    color: white;
    margin: 25px 0 15px;
}

/* FORM */

div[data-testid="stForm"] {
    background: #111a2c;
    border: 1px solid #26334b;
    border-radius: 18px;
    padding: 25px;
}

.stApp label,
.stApp [data-testid="stWidgetLabel"] p {
    color: #e2e8f0 !important;
    font-weight: 600 !important;
}

.stTextArea textarea {
    background: #0b1220 !important;
    color: #f8fafc !important;
    border: 1px solid #475569 !important;
    border-radius: 12px !important;
}

.stTextArea textarea::placeholder {
    color: #64748b !important;
}

[data-testid="stFileUploader"] {
    background: #111a2c !important;
    border: 1px dashed #8b5cf6 !important;
    border-radius: 14px !important;
    padding: 18px !important;
}

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg,#7c3aed,#0891b2);
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 12px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    border: 1px solid #a78bfa;
}

/* METRIC CARDS */

.metric-card {
    background: #111a2c;
    border: 1px solid #26334b;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
}

.metric-name {
    color: #94a3b8;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: .7px;
}

.metric-number {
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 32px;
    font-weight: 700;
    margin: 12px 0;
}

.progress-bg {
    height: 7px;
    background: #26334b;
    border-radius: 20px;
    overflow: hidden;
}

.progress-value {
    height: 7px;
    background: linear-gradient(90deg,#8b5cf6,#22d3ee);
    border-radius: 20px;
}

.metric-caption {
    color: #94a3b8;
    font-size: 11px;
    margin-top: 10px;
}

/* SKILLS */

.skill {
    display: inline-block;
    padding: 7px 12px;
    margin: 4px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}

.skill-matched {
    background: rgba(34,197,94,.12);
    color: #86efac;
    border: 1px solid rgba(34,197,94,.3);
}

.skill-missing {
    background: rgba(248,113,113,.12);
    color: #fca5a5;
    border: 1px solid rgba(248,113,113,.3);
}

.skill-detected {
    background: rgba(139,92,246,.12);
    color: #c4b5fd;
    border: 1px solid rgba(139,92,246,.3);
}

/* EXPANDERS */

[data-testid="stExpander"] {
    border: 1px solid #26334b;
    border-radius: 12px;
}

/* RECOMMENDATIONS */

[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #34415b !important;
    border-radius: 16px !important;
}

/* DOWNLOAD */

[data-testid="stDownloadButton"] button {
    background: #18243a;
    color: white !important;
    border: 1px solid #475569;
    border-radius: 10px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 12px;
    padding: 40px 0 10px;
}

.stCaption {
    color: #94a3b8 !important;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. HELPER FUNCTIONS
# =====================================================

def clamp_score(value):
    try:
        return max(0.0, min(float(value), 100.0))
    except (ValueError, TypeError):
        return 0.0


def metric_card(title, value, description):
    value = clamp_score(value)

    st.html(f"""
    <div class="metric-card">
        <div class="metric-name">
            {html.escape(title)}
        </div>

        <div class="metric-number">
            {value:.1f}%
        </div>

        <div class="progress-bg">
            <div class="progress-value"
                 style="width:{value}%">
            </div>
        </div>

        <div class="metric-caption">
            {html.escape(description)}
        </div>
    </div>
    """)


def score_gauge(score):
    score = clamp_score(score)
    angle = score * 3.6

    if score >= 75:
        status = "Strong job match"
        status_color = "#86efac"
    elif score >= 50:
        status = "Moderate job match"
        status_color = "#fcd34d"
    else:
        status = "Needs improvement"
        status_color = "#fca5a5"

    st.html(f"""
    <div style="
        background:#111a2c;
        border:1px solid #26334b;
        border-radius:20px;
        padding:25px;
        text-align:center;
        height:100%;
        box-sizing:border-box;
    ">
        <div style="
            color:#94a3b8;
            font-size:12px;
            font-weight:700;
            letter-spacing:1px;
            margin-bottom:20px;
        ">
            OVERALL JOB MATCH
        </div>

        <div style="
            width:180px;
            height:180px;
            border-radius:50%;
            background:conic-gradient(
                #8b5cf6 0deg,
                #22d3ee {angle}deg,
                #26334b {angle}deg,
                #26334b 360deg
            );
            display:flex;
            align-items:center;
            justify-content:center;
            margin:auto;
        ">
            <div style="
                width:145px;
                height:145px;
                border-radius:50%;
                background:#111a2c;
                display:flex;
                flex-direction:column;
                align-items:center;
                justify-content:center;
            ">
                <div style="
                    font-family:'Space Grotesk',sans-serif;
                    font-size:35px;
                    font-weight:700;
                    color:white;
                ">
                    {score:.1f}%
                </div>

                <div style="color:#94a3b8;font-size:11px;">
                    Match score
                </div>
            </div>
        </div>

        <div style="
            color:{status_color};
            font-size:13px;
            font-weight:600;
            margin-top:18px;
        ">
            {status}
        </div>

        <div style="
            color:#94a3b8;
            font-size:11px;
            margin-top:6px;
        ">
            Estimated resume compatibility
        </div>
    </div>
    """)


def show_skills(skills, css_class):
    if not skills:
        st.caption("No skills found.")
        return

    tags = ""

    for skill in sorted(set(skills), key=str.lower):
        tags += (
            f'<span class="skill {css_class}">'
            f'{html.escape(str(skill))}</span>'
        )

    st.html(tags)


def create_report(result):
    return f"""
# CareerAI - Resume Analysis Report

## Overall Results

- Job Match Score: {result['final_score']}%
- Text Similarity: {result['similarity_percentage']}%
- Skill Match: {result['skill_percentage']}%

## Detected Resume Skills

{', '.join(result['detected_skills']) or 'None'}

## Required Skills

{', '.join(result['required_skills']) or 'None'}

## Matched Skills

{', '.join(result['matched_skills']) or 'None'}

## Missing Skills

{', '.join(result['missing_skills']) or 'None'}

## AI Recommendations

{result['recommendations']}

---
Generated by CareerAI
"""


def create_pdf_report(result):
    """Create a downloadable PDF report using ReportLab."""

    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.enums import TA_CENTER
        from reportlab.lib.units import mm
        from reportlab.platypus import (
            SimpleDocTemplate,
            Paragraph,
            Spacer,
            Table,
            TableStyle
        )

        buffer = BytesIO()

        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            rightMargin=18 * mm,
            leftMargin=18 * mm,
            topMargin=18 * mm,
            bottomMargin=18 * mm
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            "CareerTitle",
            parent=styles["Title"],
            textColor=colors.HexColor("#6D28D9"),
            alignment=TA_CENTER,
            fontSize=24,
            spaceAfter=8
        )

        subtitle_style = ParagraphStyle(
            "CareerSubtitle",
            parent=styles["Normal"],
            alignment=TA_CENTER,
            textColor=colors.HexColor("#64748B"),
            spaceAfter=20
        )

        heading_style = ParagraphStyle(
            "CareerHeading",
            parent=styles["Heading2"],
            textColor=colors.HexColor("#6D28D9"),
            spaceBefore=14,
            spaceAfter=8
        )

        body_style = ParagraphStyle(
            "CareerBody",
            parent=styles["BodyText"],
            leading=15,
            spaceAfter=6
        )

        story = []

        story.append(Paragraph("CareerAI", title_style))
        story.append(
            Paragraph("Resume Intelligence Analysis Report", subtitle_style)
        )

        story.append(Paragraph("Overall Analysis", heading_style))

        score_data = [
            ["Job Match", "Text Similarity", "Skill Match"],
            [
                f"{result['final_score']}%",
                f"{result['similarity_percentage']}%",
                f"{result['skill_percentage']}%"
            ]
        ]

        score_table = Table(
            score_data,
            colWidths=[55 * mm, 55 * mm, 55 * mm]
        )

        score_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#6D28D9")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#F1F5F9")),
            ("TEXTCOLOR", (0, 1), (-1, 1), colors.HexColor("#111827")),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
            ("TOPPADDING", (0, 0), (-1, -1), 12),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.white)
        ]))

        story.append(score_table)

        sections = [
            ("Detected Resume Skills", result["detected_skills"]),
            ("Required Job Skills", result["required_skills"]),
            ("Matched Skills", result["matched_skills"]),
            ("Missing Skills", result["missing_skills"])
        ]

        for heading, skills in sections:
            story.append(Paragraph(heading, heading_style))

            content = ", ".join(skills) if skills else "None identified."

            story.append(
                Paragraph(html.escape(content), body_style)
            )

        story.append(Paragraph("Gemini Career Recommendations", heading_style))

        recommendation_text = str(
            result.get("recommendations", "No recommendations available.")
        )

        safe_recommendations = html.escape(recommendation_text)
        safe_recommendations = safe_recommendations.replace(
            "\n", "<br/>"
        )

        story.append(
            Paragraph(safe_recommendations, body_style)
        )

        story.append(Spacer(1, 15))

        story.append(
            Paragraph(
                "This report provides an estimated job-match assessment. "
                "It does not guarantee hiring suitability.",
                styles["Italic"]
            )
        )

        doc.build(story)

        buffer.seek(0)
        return buffer.getvalue()

    except ImportError:
        raise RuntimeError(
            "PDF report dependency missing. Run: pip install reportlab"
        )


# =====================================================
# 4. HEADER
# =====================================================

st.html("""
<div class="topbar">
    <div class="brand">
        <span class="brand-icon">✦</span>
        Career<span class="brand-ai">AI</span>
    </div>

    <div class="nav-note">
        AI Resume Intelligence &nbsp; ✦ &nbsp; Gemini Powered
    </div>
</div>
""")


# =====================================================
# 5. HERO SECTION
# =====================================================

st.html("""
<div class="hero">
    <div class="hero-badge">
        ✦ &nbsp; AI-POWERED CAREER INTELLIGENCE
    </div>

    <div class="hero-title">
        Your Resume.<br>
        <span class="gradient">Your Career, Elevated.</span>
    </div>

    <div class="hero-description">
        Turn your resume into a career advantage.
        Discover skill gaps, measure job compatibility,
        and get personalized recommendations powered by AI.
        Works across different job categories.
    </div>
</div>
""")


# =====================================================
# 6. INPUT FORM
# =====================================================

st.html("""
<div class="section-heading">
    01 &nbsp; Analyze Your Resume
</div>
""")

sample_job = """
We are looking for a Junior Python Developer / AI-ML Engineer.

Required skills:
Python, Java, SQL, Data Structures and Algorithms,
Machine Learning, Deep Learning, NLP, NumPy, Pandas,
Scikit-learn, TensorFlow, FastAPI, REST APIs and Git.

Responsibilities:
Develop Python applications, build machine learning models,
process datasets, develop REST APIs, work with SQL databases,
implement NLP solutions and collaborate using Git.

Preferred:
B.Tech in Computer Science or AI/ML, practical project
experience, problem-solving and communication skills.
"""

use_sample = st.checkbox(
    "Use sample AI/ML job description"
)

with st.form("resume_analysis_form"):

    col1, col2 = st.columns(2, gap="large")

    with col1:
        uploaded_file = st.file_uploader(
            "Upload your PDF resume",
            type=["pdf"],
            help="Upload a text-based PDF resume. Maximum size: 10 MB."
        )

    with col2:
        job_description = st.text_area(
            "Paste the job description",
            value=sample_job.strip() if use_sample else "",
            height=215,
            placeholder="Paste the complete job description here..."
        )

    submitted = st.form_submit_button(
        "✦ ANALYZE MY RESUME",
        use_container_width=True
    )

st.caption(
    "Privacy: Resume text and job description are sent to Gemini "
    "for AI recommendations. Avoid uploading sensitive personal data."
)


# =====================================================
# 7. SESSION STATE
# =====================================================

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "analysis_error" not in st.session_state:
    st.session_state.analysis_error = None


# =====================================================
# 8. RESUME ANALYSIS
# =====================================================

if submitted:

    st.session_state.analysis_result = None
    st.session_state.analysis_error = None

    if uploaded_file is None:
        st.session_state.analysis_error = (
            "Please upload your PDF resume."
        )

    elif not job_description.strip():
        st.session_state.analysis_error = (
            "Please enter a job description."
        )

    elif uploaded_file.size > 10 * 1024 * 1024:
        st.session_state.analysis_error = (
            "File is too large. Please upload a PDF smaller than 10 MB."
        )

    else:
        try:
            with st.spinner(
                "Analyzing your resume with CareerAI... Please wait."
            ):
                # Send the PDF and job description to the FastAPI backend.
                files = {
                    "resume": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }
                form_data = {
                    "job_description": job_description
                }

                response = requests.post(
                    API_URL,
                    files=files,
                    data=form_data,
                    timeout=180
                )

                # Extract a useful error message if the API rejects the request.
                if not response.ok:
                    try:
                        error_data = response.json()
                        error_message = error_data.get(
                            "detail",
                            "The backend could not analyze this resume."
                        )
                    except ValueError:
                        error_message = (
                            "The backend returned an unexpected response."
                        )

                    raise RuntimeError(
                        f"API error ({response.status_code}): {error_message}"
                    )

                response_data = response.json()

                if not response_data.get("success"):
                    raise RuntimeError(
                        response_data.get(
                            "message",
                            "Resume analysis was unsuccessful."
                        )
                    )

                # FastAPI returns the analysis inside the 'data' object.
                analysis = response_data.get("data", {})

                if not analysis:
                    raise RuntimeError(
                        "The backend returned an empty analysis result."
                    )

                # Convert backend response keys to the names used by the UI.
                recommendations = analysis.get("recommendations") or (
                    "No AI recommendations were returned."
                )

                st.session_state.analysis_result = {
                    "final_score": round(
                        float(analysis.get("resume_score", 0)), 2
                    ),
                    "similarity_percentage": round(
                        float(analysis.get("similarity_score", 0)), 2
                    ),
                    "skill_percentage": round(
                        float(analysis.get("skill_match_percentage", 0)), 2
                    ),
                    "detected_skills": analysis.get("resume_skills", []),
                    "required_skills": analysis.get("required_skills", []),
                    "matched_skills": analysis.get("matched_skills", []),
                    "missing_skills": analysis.get("missing_skills", []),
                    "recommendations": recommendations
                }

        except requests.exceptions.ConnectionError:
            st.session_state.analysis_error = (
                f"Could not connect to the CareerAI backend at {API_URL}. "
                "If deployed on Render free tier, the server may be waking up—"
                "please wait 30 seconds and try again."
            )

        except requests.exceptions.Timeout:
            st.session_state.analysis_error = (
                "The analysis request timed out. Gemini may be taking longer "
                "than expected. Please try again."
            )

        except requests.exceptions.RequestException as error:
            st.session_state.analysis_error = (
                f"Could not complete the API request: {error}"
            )

        except (ValueError, TypeError) as error:
            st.session_state.analysis_error = (
                f"The backend returned invalid analysis data: {error}"
            )

        except Exception as error:
            st.session_state.analysis_error = str(error)


# =====================================================
# 9. DISPLAY ERRORS
# =====================================================

if st.session_state.analysis_error:
    st.error(st.session_state.analysis_error)


# =====================================================
# 10. DISPLAY RESULTS
# =====================================================

result = st.session_state.analysis_result

if result:

    st.divider()

    st.html("""
    <div class="section-heading">
        02 &nbsp; Your Analysis Results
    </div>
    """)

    # SCORE GAUGE + METRICS

    col1, col2 = st.columns([1, 2], gap="large")

    with col1:
        score_gauge(result["final_score"])

    with col2:
        metric_card(
            "TEXT SIMILARITY",
            result["similarity_percentage"],
            "TF-IDF cosine similarity"
        )

        st.write("")

        metric_card(
            "SKILL MATCH",
            result["skill_percentage"],
            "Required skills found in resume"
        )

    # SKILL ANALYSIS

    st.html("""
    <div class="section-heading">
        03 &nbsp; Skill Analysis
    </div>
    """)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("#### :green[✓ Matched Skills]")
        show_skills(
            result["matched_skills"],
            "skill-matched"
        )

    with col2:
        st.markdown("#### :red[✕ Missing Skills]")
        show_skills(
            result["missing_skills"],
            "skill-missing"
        )

    with st.expander("View all detected resume skills"):
        show_skills(
            result["detected_skills"],
            "skill-detected"
        )

    with st.expander("View skills identified in job description"):
        show_skills(
            result["required_skills"],
            "skill-detected"
        )

    # GEMINI RECOMMENDATIONS

    st.html("""
    <div class="section-heading">
        04 &nbsp; AI Career Recommendations
    </div>
    """)

    with st.container(border=True):

        st.markdown("### ✦ Gemini Career Insights")

        st.caption(
            "Personalized feedback based on your resume "
            "and target job description."
        )

        recommendations = result.get("recommendations", "")

        if recommendations and recommendations.strip():
            st.markdown(recommendations)
        else:
            st.warning("No recommendations were generated.")

    # DOWNLOAD REPORTS

    st.html("""
    <div class="section-heading">
        05 &nbsp; Download Your Report
    </div>
    """)

    report_col1, report_col2 = st.columns(2)

    with report_col1:
        st.download_button(
            label="Download Markdown Report",
            data=create_report(result),
            file_name="CareerAI_Resume_Report.md",
            mime="text/markdown",
            use_container_width=True
        )

    with report_col2:
        try:
            pdf_data = create_pdf_report(result)

            st.download_button(
                label="Download PDF Report",
                data=pdf_data,
                file_name="CareerAI_Resume_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as pdf_error:
            st.error(str(pdf_error))

    st.caption(
        "This is an estimated job-match indicator, not a guarantee "
        "of hiring suitability. Results depend on the extracted text "
        "and the available skill dictionary."
    )


# =====================================================
# 11. FOOTER
# =====================================================

st.html("""
<div class="footer">
    Built with Python, Streamlit, NLP and Gemini AI
    <br><br>
    CareerAI &nbsp; ✦ &nbsp; Your Career Companion
</div>
""")