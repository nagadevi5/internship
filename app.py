import streamlit as st
import matplotlib.pyplot as plt
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
.stButton>button {
    background-color: #4CAF50;
    color: white;
    font-size: 16px;
    border-radius: 10px;
}
.stSuccess {
    background-color: #d4edda !important;
}
.stWarning {
    background-color: #fff3cd !important;
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="Student Career Prediction", layout="centered")

st.title("🎓 Student Career Prediction System")

# ---------------- REGISTRATION FORM ----------------

st.subheader("📝 Student Registration")

name = st.text_input("Enter Your Name")
email = st.text_input("Enter Your Email")
education = st.selectbox("Select Education", ["B.Sc", "B.Tech", "BCA", "MCA"])

st.subheader("💻 Select Your Technical Skills")

skills = []

if st.checkbox("Python"):
    skills.append("Python")

if st.checkbox("SQL"):
    skills.append("SQL")

if st.checkbox("HTML & CSS"):
    skills.append("HTML & CSS")

if st.checkbox("JavaScript"):
    skills.append("JavaScript")

if st.checkbox("Machine Learning"):
    skills.append("Machine Learning")

if st.checkbox("Deep Learning"):
    skills.append("Deep Learning")

# ---------------- PREDICTION BUTTON ----------------

if st.button("Predict Career"):

    # Simple Rule-Based Prediction Logic
    if "Python" in skills and "Machine Learning" in skills:
        predicted_career = "AI Engineer"
        probability = 85

    elif "Python" in skills and "SQL" in skills:
        predicted_career = "Data Scientist"
        probability = 80

    elif "HTML & CSS" in skills and "JavaScript" in skills:
        predicted_career = "Web Developer"
        probability = 75

    else:
        predicted_career = "Data Analyst"
        probability = 65
        st.markdown(f"""
    <div style='background-color:#6C63FF;padding:20px;border-radius:10px'>
    <h2 style='color:white;text-align:center;'>
    🎯 Predicted Career: {predicted_career}
    </h2>
    </div>
    """, unsafe_allow_html=True)
    st.subheader("🎯 Predicted Career")
    st.success(predicted_career)
        # ---------------- VISUAL ROADMAP ----------------

    st.subheader("🛤 Career Roadmap")

    roadmap_steps = {
        "AI Engineer": [
            "Learn Python Basics",
            "Learn Machine Learning",
            "Learn Deep Learning",
            "Build 2-3 AI Projects",
            "Apply for Internship"
        ],
        "Data Scientist": [
            "Learn Python & Pandas",
            "Learn SQL",
            "Learn Machine Learning",
            "Build Data Projects",
            "Apply for Internship"
        ],
        "Web Developer": [
            "Learn HTML & CSS",
            "Learn JavaScript",
            "Learn React",
            "Build Portfolio Website",
            "Apply for Jobs"
        ],
        "Data Analyst": [
            "Learn Excel",
            "Learn SQL",
            "Learn Power BI",
            "Build Dashboard Projects",
            "Apply for Internship"
        ]
    }

    steps = roadmap_steps[predicted_career]

    for i, step in enumerate(steps, start=1):
        st.markdown(f"### Step {i}")
        st.progress(i / len(steps))
        st.write(step)
        st.write("---")

    # ---------------- PROBABILITY GRAPH ----------------

    st.subheader("📊 Career Prediction Confidence")

    careers = ["AI Engineer", "Data Scientist", "Web Developer", "Data Analyst"]
    probabilities = [40, 40, 40, 40]

    index = careers.index(predicted_career)
    probabilities[index] = probability

    fig, ax = plt.subplots()
    ax.bar(careers, probabilities)
    ax.set_ylabel("Confidence %")
    ax.set_ylim(0, 100)
    plt.xticks(rotation=20)

    st.pyplot(fig)

    # ---------------- SKILL GAP ANALYSIS ----------------

    career_skills = {
        "AI Engineer": ["Python", "Machine Learning", "Deep Learning"],
        "Data Scientist": ["Python", "SQL", "Machine Learning"],
        "Web Developer": ["HTML & CSS", "JavaScript"],
        "Data Analyst": ["Python", "SQL"]
    }

    required = career_skills[predicted_career]
    skill_gap = list(set(required) - set(skills))

    st.subheader("🛠 Skill Gap Analysis")

    if skill_gap:
        st.warning("You need to improve these skills:")
        st.write(skill_gap)
    else:
        st.success("You already have required skills 🎉")

    # ---------------- ROADMAP ----------------

    roadmap = {
        "AI Engineer": {
            "Courses": ["Python", "Machine Learning", "Deep Learning", "TensorFlow"],
            "Path": "Step 1: Learn Python → Step 2: ML → Step 3: Deep Learning → Step 4: Build AI Projects → Internship"
        },
        "Data Scientist": {
            "Courses": ["Python", "SQL", "Statistics", "Machine Learning"],
            "Path": "Step 1: Python → Step 2: SQL → Step 3: ML → Step 4: Data Projects → Internship"
        },
        "Web Developer": {
            "Courses": ["HTML", "CSS", "JavaScript", "React"],
            "Path": "Step 1: HTML/CSS → Step 2: JavaScript → Step 3: React → Step 4: Build Portfolio"
        },
        "Data Analyst": {
            "Courses": ["Excel", "SQL", "Power BI", "Python"],
            "Path": "Step 1: Excel → Step 2: SQL → Step 3: Dashboards → Step 4: Analytics Projects"
        }
    }

    st.subheader("📚 Recommended Courses")
    st.write(roadmap[predicted_career]["Courses"])

    st.subheader("🛤 Career Roadmap")
    st.info(roadmap[predicted_career]["Path"])

    st.success("✅ Thank you for using Student Career Prediction System!")