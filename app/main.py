
import sys
import json
import tempfile
import html
from pathlib import Path
from collections import Counter

import streamlit as st


# =========================================================
# 1. PROJECT CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from document_processing.document_analyzer import DocumentAnalyzer


st.set_page_config(
    page_title="BA Insight | Requirements Intelligence",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================================
# 2. CUSTOM CSS
# =========================================================

st.html("""
<style>

.stApp {
    background-color: #F5F7FC;
    color: #17345F;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* General headings */

h1, h2, h3, h4 {
    color: #17345F;
}

/* Brand */

.brand-title {
    font-size: 30px;
    font-weight: 800;
    color: #17345F;
}

.brand-subtitle {
    font-size: 11px;
    letter-spacing: 3px;
    color: #64748B;
}

/* Local AI badge */

.local-badge {
    background: #DCFCE7;
    color: #166534;
    padding: 10px 18px;
    border-radius: 30px;
    font-size: 13px;
    font-weight: 700;
    display: inline-block;
}

/* Hero */

.hero {
    background: linear-gradient(120deg, #17345F, #35699C);
    padding: 48px;
    border-radius: 22px;
    margin-top: 28px;
    margin-bottom: 32px;
    box-shadow: 0 12px 30px rgba(23, 52, 95, 0.12);
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.18);
    color: #FFFFFF;
    padding: 10px 18px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 20px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 43px;
    font-weight: 800;
    line-height: 1.2;
    margin-bottom: 20px;
}

.hero p {
    color: #E7EEF8 !important;
    font-size: 17px;
    line-height: 1.7;
    max-width: 850px;
}

/* Upload card */

.upload-card {
    background: #FFFFFF;
    padding: 28px;
    border: 1px solid #E2E8F0;
    border-radius: 18px;
    margin-bottom: 20px;
}

.upload-card h2 {
    color: #17345F !important;
    font-size: 24px;
    font-weight: 800;
}

.upload-card p {
    color: #64748B !important;
    font-size: 15px;
    margin-bottom: 5px;
}

/* Dashboard metrics */

.metric-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 22px;
    min-height: 115px;
    margin-bottom: 15px;
}

.metric-label {
    color: #64748B;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #17345F;
    font-size: 34px;
    font-weight: 800;
    margin-top: 8px;
}

/* Section headings */

.section-heading {
    color: #17345F;
    font-size: 27px;
    font-weight: 800;
    margin-top: 35px;
    margin-bottom: 20px;
}

/* Requirement cards */

.requirement-text {
    background: #F1F5F9;
    padding: 15px;
    border-radius: 10px;
    color: #17345F;
    line-height: 1.7;
    margin-bottom: 15px;
}

.finding-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-left: 5px solid #35699C;
    padding: 18px;
    border-radius: 10px;
    margin: 12px 0;
}

.finding-title {
    color: #17345F;
    font-weight: 800;
    font-size: 16px;
}

.finding-text {
    color: #475569;
    line-height: 1.7;
    margin-top: 8px;
}

/* Buttons */

.stButton > button {
    background: #A52835;
    color: #FFFFFF;
    border: none;
    border-radius: 10px;
    padding: 13px 25px;
    font-weight: 700;
    min-height: 48px;
}

.stButton > button:hover {
    background: #85202B;
    color: #FFFFFF;
}

/* Expanders */

[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #DCE3ED;
    border-radius: 12px;
    margin-bottom: 12px;
}

[data-testid="stExpander"] summary {
    color: #17345F !important;
    font-weight: 700;
}

/* Footer */

.footer {
    text-align: center;
    color: #64748B;
    font-size: 12px;
    margin-top: 55px;
    padding: 20px;
    border-top: 1px solid #E2E8F0;
}

</style>
""")


# =========================================================
# 3. HELPER FUNCTIONS
# =========================================================

def safe_text(value):
    """Escape text before inserting it into HTML."""
    return html.escape(str(value if value is not None else ""))


def render_metric(label, value):
    """Render a dashboard metric card."""

    st.html(f"""
    <div class="metric-card">
        <div class="metric-label">{safe_text(label)}</div>
        <div class="metric-value">{value}</div>
    </div>
    """)


def get_analysis_value(analysis, key, default=None):
    """Read values from dictionaries or Pydantic objects."""

    if isinstance(analysis, dict):
        return analysis.get(key, default)

    return getattr(analysis, key, default)


def normalise_results(results):
    """Convert analyzer output into consistent dictionaries."""

    normalised = []

    for item in results:

        if not isinstance(item, dict):
            continue

        analysis = item.get("analysis", {})

        if hasattr(analysis, "model_dump"):
            analysis = analysis.model_dump()

        if not isinstance(analysis, dict):
            analysis = {}

        normalised.append({
            "requirement": item.get("requirement", ""),
            "analysis": analysis
        })

    return normalised


# =========================================================
# 4. HEADER
# =========================================================


# =========================================================
# 4. HEADER
# =========================================================

st.html("""
<div style="
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
    min-height: 90px;
    padding: 12px 4px 20px 4px;
    box-sizing: border-box;
">

    <!-- Brand section -->
    <div style="
        display: flex;
        flex-direction: column;
        justify-content: center;
        gap: 5px;
    ">

        <div style="
            color: #17345F;
            font-size: 32px;
            font-weight: 800;
            line-height: 1.4;
            padding: 2px 0;
        ">
            📘 BA Insight
        </div>

        <div style="
            color: #64748B;
            font-size: 11px;
            font-weight: 600;
            letter-spacing: 3px;
            line-height: 1.5;
        ">
            REQUIREMENTS INTELLIGENCE PLATFORM
        </div>

    </div>

    <!-- Local AI status badge -->
    <div style="
        background-color: #DCFCE7;
        color: #166534;
        padding: 11px 20px;
        border-radius: 30px;
        font-size: 13px;
        font-weight: 700;
        white-space: nowrap;
    ">
        ● Local AI Powered
    </div>

</div>
""")



# =========================================================
# 5. HERO SECTION
# =========================================================

st.html("""
<div class="hero">

    <div class="hero-tag">
        AI-POWERED BUSINESS ANALYSIS
    </div>

    <h1>
        Turn requirements into<br>
        actionable insights.
    </h1>

    <p>
        Analyse your business requirements with AI.
        Identify ambiguity, missing information,
        testability issues and improvement opportunities.
    </p>

</div>
""")


# =========================================================
# 6. DOCUMENT UPLOAD
# =========================================================

st.html("""
<div class="upload-card">

    <h2>Upload your requirements document</h2>

    <p>
        Select a PDF or Word document to begin your analysis.
    </p>

    <p>
        Supported formats: PDF and DOCX.
    </p>

</div>
""")

uploaded_file = st.file_uploader(
    "Choose your document",
    type=["pdf", "docx"],
    accept_multiple_files=False
)


if uploaded_file:

    extension = Path(uploaded_file.name).suffix.lower()

    file_size_mb = uploaded_file.size / (1024 * 1024)

    st.success(
        f"Document ready: {uploaded_file.name} "
        f"({file_size_mb:.2f} MB)"
    )

    analyse_button = st.button(
        "Analyse Document →",
        use_container_width=True
    )

    if analyse_button:

        temporary_path = None

        try:

            with st.spinner(
                "Extracting and analysing requirements using local AI..."
            ):

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=extension
                ) as temporary_file:

                    temporary_file.write(uploaded_file.getbuffer())
                    temporary_path = Path(temporary_file.name)

                try:

                    analyzer = DocumentAnalyzer()

                    raw_results = analyzer.analyze_document(
                        str(temporary_path)
                    )

                finally:

                    if temporary_path and temporary_path.exists():
                        temporary_path.unlink()

                results = normalise_results(raw_results)

                if not results:
                    raise ValueError(
                        "No analysis results were returned."
                    )

                st.session_state["analysis_results"] = results
                st.session_state["document_name"] = uploaded_file.name

            st.success("Analysis completed successfully!")

        except Exception as error:

            st.error(f"Analysis failed: {error}")


# =========================================================
# 7. ANALYSIS DASHBOARD
# =========================================================

if "analysis_results" in st.session_state:

    results = st.session_state["analysis_results"]

    document_name = st.session_state.get(
        "document_name",
        "Uploaded document"
    )

    total_requirements = len(results)

    classifications = []
    all_findings = []

    for item in results:

        analysis = item["analysis"]

        classification = get_analysis_value(
            analysis,
            "classification",
            "unclear"
        )

        classifications.append(
            str(classification).lower().replace("-", "_")
        )

        findings = get_analysis_value(
            analysis,
            "findings",
            []
        )

        if isinstance(findings, list):
            all_findings.extend(findings)

    classification_counts = Counter(classifications)

    functional_count = classification_counts["functional"]
    non_functional_count = classification_counts["non_functional"]
    mixed_count = classification_counts["mixed"]
    unclear_count = classification_counts["unclear"]

    severity_counts = Counter()

    for finding in all_findings:

        if isinstance(finding, dict):

            severity = str(
                finding.get("severity", "low")
            ).lower()

            severity_counts[severity] += 1

    # Dashboard heading

    st.divider()

    st.html("""
    <div class="section-heading">
        📊 Analysis Dashboard
    </div>
    """)

    st.caption(f"Document: {document_name}")

    # -----------------------------------------------------
    # CLASSIFICATION METRICS
    # -----------------------------------------------------

    st.html("""
    <div class="section-heading">
        Requirement Classification
    </div>
    """)

    columns = st.columns(5)

    metrics = [
        ("Total Requirements", total_requirements),
        ("Functional", functional_count),
        ("Non-functional", non_functional_count),
        ("Mixed", mixed_count),
        ("Unclear", unclear_count)
    ]

    for column, (label, value) in zip(columns, metrics):

        with column:
            render_metric(label, value)

    # -----------------------------------------------------
    # CLASSIFICATION CHART
    # -----------------------------------------------------

    st.html("""
    <div class="section-heading">
        Classification Overview
    </div>
    """)

    chart_data = {
        "Classification": [
            "Functional",
            "Non-functional",
            "Mixed",
            "Unclear"
        ],
        "Count": [
            functional_count,
            non_functional_count,
            mixed_count,
            unclear_count
        ]
    }

    st.bar_chart(
        chart_data,
        x="Classification",
        y="Count",
        color="#35699C"
    )

    # -----------------------------------------------------
    # QUALITY FINDINGS
    # -----------------------------------------------------

    st.html("""
    <div class="section-heading">
        Requirement Quality Findings
    </div>
    """)

    finding_metrics = [
        ("Total Findings", len(all_findings)),
        ("High Severity", severity_counts["high"]),
        ("Medium Severity", severity_counts["medium"]),
        ("Low Severity", severity_counts["low"])
    ]

    finding_columns = st.columns(4)

    for column, (label, value) in zip(
        finding_columns,
        finding_metrics
    ):

        with column:
            render_metric(label, value)

    # -----------------------------------------------------
    # DETAILED REQUIREMENT ANALYSIS
    # -----------------------------------------------------

    st.html("""
    <div class="section-heading">
        Detailed Requirement Analysis
    </div>
    """)

    for index, item in enumerate(results, start=1):

        analysis = item["analysis"]

        requirement = item["requirement"]

        classification = get_analysis_value(
            analysis,
            "classification",
            "unclear"
        )

        summary = get_analysis_value(
            analysis,
            "summary",
            "No summary available."
        )

        findings = get_analysis_value(
            analysis,
            "findings",
            []
        )

        questions = get_analysis_value(
            analysis,
            "clarification_questions",
            []
        )

        suggested_rewrite = get_analysis_value(
            analysis,
            "suggested_rewrite",
            None
        )

        assumptions = get_analysis_value(
            analysis,
            "assumptions",
            []
        )

        title = (
            f"Requirement {index}: "
            f"{str(classification).replace('_', ' ').title()}"
        )

        with st.expander(title, expanded=False):

            st.markdown("**Original Requirement**")

            st.html(f"""
            <div class="requirement-text">
                {safe_text(requirement)}
            </div>
            """)

            st.markdown("**AI Classification**")

            st.info(
                str(classification).replace("_", " ").title()
            )

            st.markdown("**Analysis Summary**")

            st.write(summary)

            # Findings

            st.markdown("### Quality Findings")

            if findings:

                for finding in findings:

                    if not isinstance(finding, dict):
                        continue

                    category = finding.get("category", "other")
                    severity = finding.get("severity", "low")
                    evidence = finding.get("evidence", "")
                    explanation = finding.get("explanation", "")
                    recommendation = finding.get("recommendation", "")

                    st.html(f"""
                    <div class="finding-card">

                        <div class="finding-title">
                            {safe_text(str(category).replace("_", " ").title())}
                            &nbsp; | &nbsp;
                            {safe_text(str(severity).upper())}
                        </div>

                        <div class="finding-text">

                            <b>Evidence:</b>
                            {safe_text(evidence)}

                            <br><br>

                            <b>Explanation:</b>
                            {safe_text(explanation)}

                            <br><br>

                            <b>Recommendation:</b>
                            {safe_text(recommendation)}

                        </div>

                    </div>
                    """)

            else:

                st.success("No quality findings identified.")

            # Clarification questions

            st.markdown("### Clarification Questions")

            if isinstance(questions, list) and questions:

                for question in questions:
                    st.markdown(f"- {question}")

            else:

                st.write("No clarification questions generated.")

            # Suggested rewrite

            st.markdown("### Suggested Requirement Rewrite")

            if suggested_rewrite:

                st.success(suggested_rewrite)

            else:

                st.write("No suggested rewrite available.")

            # Assumptions

            st.markdown("### Assumptions")

            if isinstance(assumptions, list) and assumptions:

                for assumption in assumptions:
                    st.markdown(f"- {assumption}")

            else:

                st.write("No assumptions identified.")

    # =====================================================
    # 8. DOWNLOAD REPORT
    # =====================================================

    st.divider()

    report = {
        "application": "BA Insight",
        "document": document_name,
        "total_requirements": total_requirements,
        "results": results
    }

    report_json = json.dumps(
        report,
        indent=4,
        ensure_ascii=False
    )

    st.download_button(
        label="📥 Download Analysis Report (JSON)",
        data=report_json,
        file_name="ba_insight_analysis_report.json",
        mime="application/json",
        use_container_width=True
    )


# =========================================================
# 9. HOW IT WORKS
# =========================================================

st.divider()

st.html("""
<div class="section-heading">
    How It Works
</div>
""")

step1, step2, step3 = st.columns(3)

with step1:

    st.html("""
    <div class="metric-card">
        <div class="metric-label">STEP 01</div>
        <h3>📄 Extract</h3>
        <p style="color:#64748B; line-height:1.7;">
            Extract requirements from PDF and Word documents.
        </p>
    </div>
    """)

with step2:

    st.html("""
    <div class="metric-card">
        <div class="metric-label">STEP 02</div>
        <h3>🧠 Analyse</h3>
        <p style="color:#64748B; line-height:1.7;">
            AI identifies gaps, ambiguity and requirement quality issues.
        </p>
    </div>
    """)

with step3:

    st.html("""
    <div class="metric-card">
        <div class="metric-label">STEP 03</div>
        <h3>📊 Report</h3>
        <p style="color:#64748B; line-height:1.7;">
            Review findings and download analysis results.
        </p>
    </div>
    """)


# =========================================================
# 10. FOOTER
# =========================================================

st.html("""
<div class="footer">
    BA Insight | Requirements Intelligence Platform
    <br>
    Powered by local AI and Python
</div>
""")
