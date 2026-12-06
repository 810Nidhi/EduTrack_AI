import streamlit as st
import pandas as pd
import joblib
import os
# 1. PAGE SETTINGS
st.set_page_config(
    page_title="EduTrack AI",
    page_icon="📚",
    layout="centered"
)
# 2. LOAD TRAINED MODEL
if not os.path.exists("models/model_simple.pkl"):
    st.error("Trained model not found!")
    st.stop()
saved_model = joblib.load("models/model_simple.pkl")
model = saved_model["model"]
features = saved_model["features"]
# 3. APPLICATION TITLE
st.title("📚 EduTrack AI")
st.subheader("Student Performance Predictor")
st.write(
    "EduTrack AI uses Machine Learning to estimate "
    "a student's final academic grade based on previous "
    "examination marks and academic information."
)
st.divider()
# 4. STUDENT DETAILS
st.header("📝 Enter Student Details")
st.write(
    "Enter your previous examination marks and "
    "academic details below."
)
with st.form("student_form"):
    st.subheader("A. Marks Conversion")
    col1, col2 = st.columns(2)
    with col1:
        st.write("**First Examination (G1)**")
        marks1 = st.number_input(
            "Marks obtained in first examination",
            min_value=0.0,
            value=75.0
        )
        total1 = st.number_input(
            "Maximum marks in first examination",
            min_value=1.0,
            value=100.0
        )
    with col2:
        st.write("**Second Examination (G2)**")
        marks2 = st.number_input(
            "Marks obtained in second examination",
            min_value=0.0,
            value=80.0
        )
        total2 = st.number_input(
            "Maximum marks in second examination",
            min_value=1.0,
            value=100.0
        )
    st.caption(
        "Example: 75 marks out of 100 will be converted "
        "to 15 marks out of 20."
    )
    st.divider()
    st.subheader("B. Additional Academic Details")
    studytime = st.selectbox(
        "Weekly study time",
        [1, 2, 3, 4],
        format_func=lambda x: {
            1: "Less than 2 hours",
            2: "2–5 hours",
            3: "5–10 hours",
            4: "More than 10 hours"
        }[x]
    )
    failures = st.selectbox(
        "Number of previous class failures",
        [0, 1, 2, 3],
        format_func=lambda x: {
            0: "None",
            1: "One",
            2: "Two",
            3: "Three or more"
        }[x]
    )
    absences = st.number_input(
        "Number of school absences",
        min_value=0,
        value=5,
        step=1
    )
    submit = st.form_submit_button(
        "Predict Final Grade",
        use_container_width=True
    )
# 5. CONVERT MARKS AND GENERATE PREDICTION
if submit:
    if marks1 > total1 or marks2 > total2:
        st.error(
            "Marks obtained cannot be greater than "
            "the maximum marks."
        )
    else:
        g1 = (marks1 / total1) * 20
        g2 = (marks2 / total2) * 20
        st.divider()
        st.header("📊 Marks Conversion Result")
        col1, col2 = st.columns(2)
        col1.metric(
            "First Examination (G1)",
            f"{g1:.2f} / 20"
        )
        col2.metric(
            "Second Examination (G2)",
            f"{g2:.2f} / 20"
        )
        student_data = pd.DataFrame(
            [[g1, g2, studytime, failures, absences]],
            columns=features
        )
        prediction = model.predict(student_data)[0]
        prediction = max(0, min(20, prediction))
        prediction = round(float(prediction), 2)
        predicted_marks_100 = round(prediction * 5, 2)
        # 6. DISPLAY PREDICTION
        st.divider()
        st.header("🎯 Final Grade Prediction")
        st.metric(
            "Predicted Final Grade (G3)",
            f"{prediction} / 20"
        )
        if prediction < 10:
            st.error("🔴 Risk of Not Passing")
            st.write(
                "The predicted grade is below the passing "
                "reference mark of 10. Additional revision "
                "and academic support may be helpful."
            )
        elif prediction < 12:
            st.warning("🟠 Needs Improvement")
            st.write(
                "The predicted grade is above the passing "
                "reference mark, but there is room for improvement."
            )
        else:
            st.success("🟢 Good Academic Progress")
            st.write(
                "The prediction indicates encouraging "
                "academic progress."
            )
        st.caption(
            "This is an AI-generated estimate, not a guaranteed "
            "examination result."
        )
        st.metric("Predicted G3 (out of 20)", prediction)
        st.metric("Predicted Marks (out of 100)", predicted_marks_100)
       # 7. ACADEMIC PERFORMANCE GRAPH
        st.divider()
        st.header("📈 Academic Performance")
        graph_data = pd.DataFrame(
            {
                "Marks": [g1, g2, prediction]
            },
            index=[
                "First Examination (G1)",
                "Second Examination (G2)",
                "Predicted Final Grade (G3)"
            ]
        )
        st.bar_chart(
            graph_data,
            horizontal=True,
            height=300
        )
        st.caption(
            "Comparison of previous examination marks "
            "and predicted final grade. All marks are out of 20."
        )
# 8. ACADEMIC SUGGESTIONS
        st.divider()
        st.header("💡 Academic Suggestions")
        suggestions = []
        if g1 < 10 or g2 < 10:
            suggestions.append(
                "Revise basic concepts and practise "
                "textbook questions regularly."
            )
        if g2 < g1:
            suggestions.append(
                "Identify the topics where marks decreased "
                "and give them additional attention."
            )
        if studytime <= 2:
            suggestions.append(
                "Try following a regular weekly study timetable."
            )
        if failures > 0:
            suggestions.append(
                "Strengthen fundamental concepts and seek "
                "guidance from teachers when needed."
            )
        if absences >= 10:
            suggestions.append(
                "Complete lessons missed during school absences."
            )
        if g1 >= 10 and g2 >= 10 and g2 >= g1:
            suggestions.append(
                "Continue your regular revision and "
                "maintain your academic progress."
            )
        if not suggestions:
            suggestions.append(
                "Continue practising questions and reviewing "
                "your mistakes regularly."
            )
        for number, suggestion in enumerate(suggestions, start=1):
            st.write(f"**{number}.** {suggestion}")
# 9. FOOTER
st.divider()