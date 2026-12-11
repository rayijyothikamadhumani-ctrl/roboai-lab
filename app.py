import streamlit as st
import pandas as pd
import numpy as np
from translations import LANGUAGES, get_text

# 1. Page Setup
st.set_page_config(page_title="RoboAI-Lab", page_icon="🤖", layout="wide")

# 2. Custom RoboAI Dark Theme
st.markdown("""
    <style>
    .stApp { background-color: #0b1120; color: #f8fafc; }
    .welcome-card {
        background-color: #111827;
        border-left: 4px solid #38bdf8;
        padding: 20px;
        border-radius: 8px;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Sidebar Navigation (All 14 Languages)
st.sidebar.title("🤖 RoboAI-Lab")
st.sidebar.caption("AI & Robotics Study Companion")
language = st.sidebar.selectbox("Select Language (14)", LANGUAGES)
track = st.sidebar.radio("Learning Track", ["AI Basics", "Robotics Hardware", "Math & Logic"])

t = get_text(language)

# 4. Main Header & Welcome Card
st.title(t["title"])
st.write(f"**Active Language:** {language} | **Current Track:** {track}")

st.markdown(f"""
    <div class="welcome-card">
        <h3>{t["welcome_head"]}</h3>
        <p>{t["welcome_body"]}</p>
    </div>
""", unsafe_allow_html=True)

# 5. What-If Simulator Section
st.subheader(t["sim_head"])

col1, col2 = st.columns(2)
with col1:
    motor_speed = st.slider(t["speed"], min_value=10, max_value=100, value=50)
with col2:
    payload_kg = st.slider(t["weight"], min_value=0, max_value=20, value=5)

# 6. Calculate Battery Life over 10 Hours
hours = np.arange(0, 11)
drain_rate = (motor_speed * 0.12) + (payload_kg * 0.4)
battery_level = np.maximum(100 - (drain_rate * hours), 0)

# 7. Create Table & Display Live Chart
chart_data = pd.DataFrame({
    "Hour": hours,
    "Battery Remaining (%)": battery_level
}).set_index("Hour")

st.line_chart(chart_data)

# 8. Show Quick Result
runtime = round(100 / drain_rate, 1)
st.info(f"🔋 Estimated Robot Runtime: **{runtime} hours** at {motor_speed}% speed with {payload_kg} kg load.")

st.divider()

# 9. Mini-Quiz Section
st.subheader("🧠 Quick Concept Check")

QUIZZES = {
    "AI Basics": {
        "q": "In a basic AI loop, what comes right after sensing data?",
        "options": ["Processing / Decision", "Painting the chassis", "Turning off power"],
        "answer": "Processing / Decision"
    },
    "Robotics Hardware": {
        "q": "Which component converts electrical energy into mechanical motion?",
        "options": ["Actuator / Motor", "Resistor", "USB Cable"],
        "answer": "Actuator / Motor"
    },
    "Math & Logic": {
        "q": "In boolean logic, when is (True AND False) equal to True?",
        "options": ["Never (it is False)", "Always", "Only when speed > 50"],
        "answer": "Never (it is False)"
    }
}

quiz = QUIZZES[track]
choice = st.radio(quiz["q"], quiz["options"], key=f"quiz_{track}")
if st.button("Check Answer"):
    if choice == quiz["answer"]:
        st.success("Correct! Great job explaining the concept.")
    else:
        st.warning(f"Not quite — the key idea is: **{quiz['answer']}**.")

# 10. Study Notes & Export
st.subheader("📝 Study Notes")
default_note = f"Track: {track} | Language: {language}\nSimulator snapshot: Speed={motor_speed}%, Load={payload_kg}kg, Runtime={runtime}h\nMy takeaway: "
notes = st.text_area("Write your own summary in plain words:", value=default_note, height=110)

st.download_button(
    label="⬇️ Download Notes (.txt)",
    data=notes,
    file_name=f"roboai_notes_{track.lower().replace(' ', '_')}.txt",
    mime="text/plain"
)