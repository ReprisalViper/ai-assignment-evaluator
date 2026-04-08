# 🎓 AI Assignment Evaluator

<div align="center">

![Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)
![OpenAI](https://img.shields.io/badge/OpenAI-AI%20Powered-black?style=for-the-badge&logo=openai)
![Status](https://img.shields.io/badge/Status-Working-success?style=for-the-badge)

**An interactive AI-powered app that reads assignment instructions, rubrics, and student submissions to estimate a likely grade, highlight weaknesses, and suggest improvements.**

</div>

---

## ✨ What this project does

This project helps students understand how their work might be graded **before submitting it**.

The app lets a user upload:
- assignment instructions
- grading rubric
- student submission

Then it:
- extracts the text from the uploaded files
- uses AI to break the rubric into structured criteria
- evaluates the submission against each criterion
- estimates a **likely grade**
- points out **where marks may be lost**
- gives practical improvement suggestions

---

## 🚀 Why this project matters

Many students lose marks because they:
- miss a rubric requirement
- misunderstand instructions
- answer correctly but do not explain enough
- forget formatting, support, or depth

This tool acts like a **smart pre-submission checker**.

Instead of only saying _"good"_ or _"bad"_, it explains:
- what is already strong
- what is partially met
- what is missing
- what to improve next

---

## 🧠 Core workflow

```mermaid
flowchart TD
    A[Upload Instructions] --> D[Extract Text]
    B[Upload Rubric] --> D
    C[Upload Submission] --> D
    D --> E[AI Parses Rubric Criteria]
    E --> F[AI Evaluates Submission]
    F --> G[Likely Grade Calculator]
    G --> H[Final Feedback Report]