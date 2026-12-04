# 📚 StudySync – AI Study Assistant

### Your Personal AI-Powered Learning Planner

StudySync is an AI-powered study assistant developed using Python and Google Gemini. It helps students create personalized 7-day study plans based on their learning topics, current skill levels, and available study hours.

The application uses Generative AI to provide structured learning objectives, daily practice activities, and revision suggestions.

## 🚀 Features

- **Topic-Based Learning:** Enter any subject or topic you want to learn.
- **Personalized Study Plans:** Generate a customized 7-day study schedule.
- **Skill-Level Selection:** Choose Beginner, Intermediate, or Advanced.
- **Flexible Study Hours:** Set your available daily study time.
- **Daily Practice Tasks:** Receive practical activities for each day.
- **Revision Checklist:** Get suggestions to revise what you learned.
- **Download Study Plan:** Download your generated plan as a text file.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Google Gemini API | AI-powered study plan generation |
| Streamlit | Web application interface |
| Google GenAI SDK | Gemini API integration |
| Python Dotenv | Secure API key management |

## 📂 Project Structure

```text
StudySync_AI_Study_Assistant/
│
├── app.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd StudySync_AI_Study_Assistant
```

### Step 2: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 3: Get Google Gemini API Key

1. Visit https://aistudio.google.com/app/apikey
2. Sign in with your Google account.
3. Generate a Gemini API key.
4. Copy the API key.

### Step 4: Configure Environment Variables

Create a `.env` file in the project folder.

Add:

```env
GEMINI_API_KEY=your_actual_api_key
```

**Important:** Never upload your `.env` file or expose your API key publicly.

### Step 5: Run the Application

Open the terminal and execute:

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 💡 How to Use

1. Open the StudySync application.
2. Enter your learning topic.
3. Select your skill level.
4. Enter your available daily study hours.
5. Add your learning goal (optional).
6. Click the Generate 7-Day Study Plan button.
7. View and download your personalized study plan.

## 🔄 Project Workflow

```text
User Input
    ↓
Streamlit Interface
    ↓
Python Application
    ↓
Google Gemini API
    ↓
AI-Generated Study Plan
    ↓
Display and Download
```

## 🎯 Learning Outcomes

Through this project, I learned:

- Fundamentals of Generative AI.
- Integrating AI APIs with Python.
- Using Google Gemini for text generation.
- Building interactive applications with Streamlit.
- Creating effective prompts for AI responses.
- Managing API keys using environment variables.

## 🔮 Future Enhancements

- User login and personalized profiles.
- Study progress tracking.
- AI-generated quizzes.
- Learning resource recommendations.
- PDF export functionality.
- Daily study reminders.

## 👩‍💻 Project Information

**Project Name:** StudySync – AI Study Assistant

**Module:** Module 05 – AI Tools & Mini Project

**Domain:** Artificial Intelligence and Machine Learning

**Programming Language:** Python

**AI Model Provider:** Google Gemini

## 📌 Conclusion

StudySync demonstrates how Generative AI can be integrated into a Python application to make learning more personalized and productive. It provides students with a structured approach to planning their learning journey.

---

**Developed as part of the AI & Python Learning Journey.** 🚀

