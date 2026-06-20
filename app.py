import streamlit as st

from scorer import score_prompt
from scorer import get_grade
from rewriter import rewrite_prompt

st.set_page_config(
    page_title="Prompt Quality Analyzer",
    layout="wide"
)

st.title("🚀 Prompt Quality Analyzer")

prompt = st.text_area(
    "Paste your prompt below",
    height=200
)

if st.button("Analyze Prompt"):

    if prompt.strip():

        result = score_prompt(prompt)

        score = result["total"]

        grade = get_grade(score)

        st.progress(score / 100)

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Prompt Score",
                f"{score}/100"
            )

        with col2:
            st.metric(
                "Grade",
                grade
            )

        st.subheader("Score Breakdown")

        st.json(result["breakdown"])

        strengths = []
        weaknesses = []

        for category, category_score in result["breakdown"].items():

            if category_score > 10:
                strengths.append(category)

            else:
                weaknesses.append(category)

        st.subheader("✅ Strengths")

        if strengths:
            for item in strengths:
                st.write(item)

        st.subheader("❌ Weaknesses")

        if weaknesses:
            for item in weaknesses:
                st.write(item)

        suggestions = []

        if result["breakdown"]["context"] == 0:
            suggestions.append(
                "Add background information or context."
            )

        if result["breakdown"]["structure"] == 0:
            suggestions.append(
                "Use 'Act as...' to define a role."
            )

        if result["breakdown"]["constraints"] == 0:
            suggestions.append(
                "Specify output format, length, or constraints."
            )

        st.subheader("💡 Suggestions")

        if suggestions:
            for item in suggestions:
                st.write("•", item)
        else:
            st.success(
                "Great prompt! Very few improvements needed."
            )

        st.subheader("✨ Rewritten Prompt")

        improved_prompt = rewrite_prompt(prompt)

        st.text_area(
            "Improved Version",
            improved_prompt,
            height=300
        )

    else:
        st.warning("Please enter a prompt.")