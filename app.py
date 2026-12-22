import streamlit as st

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Smart Student Planner",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------
# APP TITLE
# --------------------------------

st.title("🎓 Smart Student Planner")

st.write(
    "Plan your study time smartly and prepare "
    "for your upcoming examinations!"
)

st.divider()

# --------------------------------
# USER INPUTS
# --------------------------------

st.header("📚 Enter Your Study Details")

# Number of subjects
num_subjects = st.slider(
    "How many subjects do you have?",
    min_value=1,
    max_value=12,
    value=5
)

# Daily study hours
daily_hours = st.slider(
    "How many hours can you study daily?",
    min_value=1.0,
    max_value=12.0,
    value=4.0,
    step=0.5
)

# Days until examination
exam_days = st.slider(
    "How many days are left until your exams?",
    min_value=1,
    max_value=365,
    value=30
)

st.divider()

# --------------------------------
# SUBJECT NAMES
# --------------------------------

st.header("📝 Enter Your Subject Names")

subjects = []

for i in range(num_subjects):

    subject = st.text_input(
        f"Subject {i + 1}",
        value=f"Subject {i + 1}",
        key=f"subject_{i}"
    )

    subjects.append(subject.strip() or f"Subject {i + 1}")

st.divider()

# --------------------------------
# CALCULATIONS
# --------------------------------

total_hours = daily_hours * exam_days

hours_per_subject = total_hours / num_subjects

# --------------------------------
# DISPLAY METRICS
# --------------------------------

st.header("📊 Your Study Plan")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Total Subjects",
        value=num_subjects
    )

with col2:
    st.metric(
        label="Daily Study Hours",
        value=f"{daily_hours:.1f} hrs"
    )

with col3:
    st.metric(
        label="Days Until Exams",
        value=exam_days
    )

st.divider()

# Total study hours
st.subheader("⏰ Total Available Study Hours")

st.metric(
    label="Total Study Time",
    value=f"{total_hours:.1f} Hours"
)

# --------------------------------
# HOURS PER SUBJECT
# --------------------------------

st.subheader("📖 Study Hours Per Subject")

st.write(
    "Your total study time is divided equally "
    "among all your subjects."
)

for subject in subjects:

    st.metric(
        label=subject,
        value=f"{hours_per_subject:.2f} Hours"
    )

# --------------------------------
# STUDY DISTRIBUTION CHART
# --------------------------------

st.divider()

st.subheader("📈 Study Hours Distribution")

chart_data = {
    "Subject": subjects,
    "Study Hours": [hours_per_subject] * num_subjects
}

st.bar_chart(
    chart_data,
    x="Subject",
    y="Study Hours",
    color="#4CAF50"
)

# --------------------------------
# STUDY SUMMARY
# --------------------------------

st.divider()

st.header("🌟 Your Study Summary")

st.success(
    f"""
    You have {exam_days} days remaining until your exams.

    - Daily study time: {daily_hours:.1f} hours
    - Total study time: {total_hours:.1f} hours
    - Number of subjects: {num_subjects}
    - Hours per subject: {hours_per_subject:.2f} hours

    Stay consistent and achieve your goals!
    """
)

st.info(
    "💡 Tip: Follow your study plan daily and "
    "take short breaks between study sessions."
)

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "🎓 Smart Student Planner | Built using Python and Streamlit"
)
