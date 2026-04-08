import streamlit as st
from utils.file_parser import extract_file_text
from utils.rubric_parser import parse_rubric_with_ai
from utils.evaluator import evaluate_submission_with_ai
from utils.report_generator import calculate_likely_grade

st.set_page_config(page_title="AI Assignment Evaluator", layout="wide")

st.title("AI Assignment Evaluator")
st.write("Upload the assignment instructions, rubric, and student submission.")

# -----------------------------
# File Uploads
# -----------------------------
instructions_file = st.file_uploader(
    "Upload Assignment Instructions",
    type=["pdf", "docx"],
    key="instructions"
)

rubric_file = st.file_uploader(
    "Upload Rubric",
    type=["pdf", "docx"],
    key="rubric"
)

submission_file = st.file_uploader(
    "Upload Student Submission",
    type=["pdf", "docx"],
    key="submission"
)

# -----------------------------
# Buttons Row
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    extract_clicked = st.button("Extract Text")

with col2:
    analyze_clicked = st.button("Analyze Rubric with AI")

with col3:
    evaluate_clicked = st.button("Evaluate Submission with AI")

# -----------------------------
# Step 1: Extract Text
# -----------------------------
if extract_clicked:
    if not instructions_file or not rubric_file or not submission_file:
        st.warning("Please upload all 3 files before extracting text.")
    else:
        st.session_state["instructions_text"] = extract_file_text(instructions_file)
        st.session_state["rubric_text"] = extract_file_text(rubric_file)
        st.session_state["submission_text"] = extract_file_text(submission_file)

        st.success("Text extracted successfully. Raw extracted text is hidden from view.")

# -----------------------------
# Show uploaded file names only
# -----------------------------
if "instructions_text" in st.session_state:
    st.subheader("Uploaded Files")
    if instructions_file:
        st.write(f"**Instructions:** {instructions_file.name}")
    if rubric_file:
        st.write(f"**Rubric:** {rubric_file.name}")
    if submission_file:
        st.write(f"**Submission:** {submission_file.name}")

# -----------------------------
# Step 2: Analyze Rubric
# -----------------------------
if analyze_clicked:
    if "rubric_text" not in st.session_state:
        st.warning("Please extract text first.")
    else:
        with st.spinner("Parsing rubric with AI..."):
            rubric_result = parse_rubric_with_ai(st.session_state["rubric_text"])
            st.session_state["rubric_result"] = rubric_result

        if "criteria" in rubric_result:
            st.success("Rubric analyzed successfully.")
        else:
            st.error("Rubric analysis failed.")
            if "error" in rubric_result:
                st.write(rubric_result["error"])

# -----------------------------
# Show rubric criteria summary only
# -----------------------------
if "rubric_result" in st.session_state and "criteria" in st.session_state["rubric_result"]:
    st.subheader("Rubric Criteria Summary")

    for i, item in enumerate(st.session_state["rubric_result"]["criteria"], start=1):
        st.markdown(f"**{i}. {item.get('name', 'Unnamed Criterion')}**")
        st.write(item.get("description", "No description"))
        max_marks = item.get("max_marks", 0)
        if max_marks:
            st.write(f"Max Marks: {max_marks}")
        st.write("---")

# -----------------------------
# Step 3: Evaluate Submission
# -----------------------------
if evaluate_clicked:
    if "rubric_result" not in st.session_state or "criteria" not in st.session_state["rubric_result"]:
        st.warning("Please analyze the rubric first.")
    elif "submission_text" not in st.session_state or "instructions_text" not in st.session_state:
        st.warning("Please extract text first.")
    else:
        with st.spinner("Evaluating submission against rubric..."):
            evaluation_result = evaluate_submission_with_ai(
                st.session_state["rubric_result"]["criteria"],
                st.session_state["instructions_text"],
                st.session_state["submission_text"]
            )
            st.session_state["evaluation_result"] = evaluation_result
            st.session_state["grade_report"] = calculate_likely_grade(evaluation_result)

        if "results" in evaluation_result:
            st.success("Submission evaluated successfully.")
        else:
            st.error("Submission evaluation failed.")
            if "error" in evaluation_result:
                st.write(evaluation_result["error"])

# -----------------------------
# Display final feedback only
# -----------------------------
if "evaluation_result" in st.session_state and "results" in st.session_state["evaluation_result"]:
    st.subheader("Criterion-by-Criterion Feedback")

    for i, result in enumerate(st.session_state["evaluation_result"]["results"], start=1):
        st.markdown(f"### {i}. {result.get('criterion', 'Unnamed Criterion')}")
        st.write(f"**Status:** {result.get('status', 'unknown')}")
        st.write(f"**Score Estimate:** {result.get('score_estimate', 0)} / {result.get('max_score', 5)}")
        st.write(f"**Reason:** {result.get('reason', 'No reason provided')}")

        missing_items = result.get("missing", [])
        suggestions = result.get("suggestions", [])

        if missing_items:
            st.write("**Missing:**")
            for item in missing_items:
                st.write(f"- {item}")

        if suggestions:
            st.write("**Suggestions:**")
            for item in suggestions:
                st.write(f"- {item}")

        st.write("---")

    st.subheader("Overall Summary")
    st.write(st.session_state["evaluation_result"].get("overall_summary", "No summary available."))

    risk_areas = st.session_state["evaluation_result"].get("overall_risk_areas", [])
    if risk_areas:
        st.write("**Overall Risk Areas:**")
        for risk in risk_areas:
            st.write(f"- {risk}")

# -----------------------------
# Display likely grade report only
# -----------------------------
if "grade_report" in st.session_state:
    report = st.session_state["grade_report"]

    if "error" not in report:
        st.divider()
        st.header("Likely Grade Report")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Likely Grade", f"{report['likely_percentage']}%")

        with col2:
            st.metric("Grade Band", report["grade_band"])

        with col3:
            st.metric("Points at Risk", f"{report['points_at_risk']} / {report['total_possible']}")

        st.write(f"**Total Earned:** {report['total_earned']} / {report['total_possible']}")

        if report["strengths"]:
            st.subheader("Strongest Areas")
            for item in report["strengths"]:
                st.write(f"- {item}")

        if report["weak_areas"]:
            st.subheader("Weakest Areas")
            for item in report["weak_areas"]:
                st.write(f"- {item}")

        st.subheader("Score Breakdown")
        for item in report["breakdown"]:
            st.write(
                f"- {item['criterion']}: {item['score']} / {item['max_score']} "
                f"({item['percent']}%) | Status: {item['status']}"
            )