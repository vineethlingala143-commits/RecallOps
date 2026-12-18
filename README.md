# 🧠 RecallOps – AI Incident Intelligence Agent

### AI-Powered Software Incident Analysis and Memory System

RecallOps is an AI-powered incident intelligence application designed to help developers analyse software incidents, identify possible root causes, recommend resolutions, and learn from previously recorded incidents.

It combines Generative AI with persistent incident storage to make software troubleshooting more organised and informative.

## 🚀 Features

- **AI Incident Analysis:** Analyses software failures using Groq AI.
- **Root Cause Identification:** Suggests possible reasons behind incidents.
- **Investigation Guidance:** Provides recommended investigation steps.
- **Resolution Suggestions:** Recommends possible solutions.
- **Persistent Incident Memory:** Stores incident records using SQLite.
- **Incident Retrieval:** Retrieves previously saved incidents.
- **Pattern Reflection:** Identifies repeated root causes from stored records.
- **Incident History:** Displays previously recorded incidents.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Groq AI | AI-powered incident analysis |
| SQLite | Persistent incident storage |
| Python-dotenv | Environment variable management |

## 📂 Project Structure

```text
RecallOps/
│
├── app.py
├── agent.py
├── memory.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd RecallOps
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your `.env` file to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## 🔍 How RecallOps Works

1. Enter the software service name.
2. Describe the incident.
3. Select the incident severity.
4. RecallOps retrieves matching saved incidents from SQLite.
5. Groq AI analyses the incident and suggests possible resolutions.
6. Record the confirmed root cause and resolution.
7. Save the incident for future reference.

## 🎯 Project Objective

The main objective of RecallOps is to improve software incident analysis by combining AI-generated insights with stored incident knowledge.

It aims to help developers understand recurring failures and make troubleshooting more systematic.

## 👩‍💻 Developed By

**Munipalli Sahithya**

B.Tech – Computer Science and Engineering (AI & ML)

## 📌 Project Status

Working prototype – AI analysis and SQLite-based incident storage.

---

⭐ If you find this project interesting, consider starring this repository!
