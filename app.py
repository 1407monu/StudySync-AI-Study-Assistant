
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(
    page_title="StudySync",
    page_icon="📚",
    layout="centered"
)

st.title("📚 StudySync")
st.subheader("Your Personal AI Study Assistant")

topic = st.text_input("What do you want to learn?")

level = st.selectbox(
    "Select your skill level",
    ["Beginner", "Intermediate", "Advanced"]
)

hours = st.number_input(
    "Daily study hours",
    min_value=0.5,
    max_value=12.0,
    value=2.0
)

goal = st.text_area("Your learning goal (optional)")

if st.button("Generate 7-Day Study Plan"):

    api_key = os.getenv("GEMINI_API_KEY")

    if not topic.strip():
        st.warning("Please enter a learning topic.")

    elif not api_key:
        st.error("Gemini API key is missing in .env")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = f"""
            Create a personalized 7-day study plan.

            Topic: {topic}
            Level: {level}
            Daily hours: {hours}
            Goal: {goal}

            Include for each day:
            1. Learning objectives
            2. Topics to study
            3. Time allocation
            4. Practice tasks
            5. Self-assessment questions

            Finish with a revision checklist.
            Make it easy to understand.
            """

            with st.spinner("Generating your study plan..."):
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

            st.success("Your study plan is ready!")
            st.markdown(response.text)

            st.download_button(
                "Download Study Plan",
                response.text,
                file_name="study_plan.txt"
            )

        except Exception as e:
            st.error(f"Something went wrong: {e}")
