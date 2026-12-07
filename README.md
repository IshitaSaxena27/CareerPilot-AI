# 🚀 CareerPilot AI
### Your Intelligent AI-Powered Career Companion

<p align="center">
  <b>Discover Opportunities • Analyze Skills • Match Jobs • Build Your Career</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Flask-Backend-black?logo=flask" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange?logo=scikitlearn" />
  <img src="https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite" />
  <img src="https://img.shields.io/badge/Status-Developed-success" />
</p>

---

## 📌 Overview

**CareerPilot AI** is an intelligent, AI-powered career assistance platform designed to simplify the job search process. It helps job seekers analyze their resumes, discover relevant job opportunities, identify missing skills, prepare for interviews, and manage their applications through a unified dashboard.

The platform combines Machine Learning, resume parsing, job API integration, and intelligent matching techniques to provide a more personalized career discovery experience.

Instead of manually searching through hundreds of job listings, users can explore opportunities that align with their existing skills and career goals.

## ✨ Key Features

| Feature | Description |
|---|---|
| 👤 User Authentication | Secure registration and login functionality |
| 📄 Resume Analysis | Upload and analyze resumes to extract relevant information |
| 🧠 AI Job Matching | Match resumes with job descriptions using ML-based similarity |
| 🔍 Job Exploration | Discover job opportunities through external job API integration |
| 📊 Skill Gap Analysis | Identify missing skills and areas for improvement |
| 🎯 ATS Analysis | Evaluate resume relevance and presentation |
| 🎤 Interview Preparation | Access interview preparation functionality |
| 📌 Application Tracker | Track job applications and update their statuses |
| 👨‍💻 Profile Management | Maintain personal and professional information |
| 📈 Dashboard | View career insights and application information in one place |

## 🖥️ Application Screenshots

### 1. Main Landing Page

![Main Window](uploads/Main_Window.png)

### 2. User Dashboard

![Dashboard](uploads/Dashboard_1.png)

![Dashboard Analytics](uploads/Dashboard_2.png)

### 3. Job Exploration

![Explore Jobs](uploads/Explore.png)

### 4. AI-Powered Job Matches

![Job Matches](uploads/Job_Matches.png)

### 5. Resume Analysis

![Resume Analysis](uploads/Resume_Analysis.png)

### 6. Application Tracking

![Application Tracker](uploads/Tracker.png)

### 7. User Profile

![My Profile](uploads/My_Profile.png)

### 8. Authentication

![Login](uploads/Login.png)

![Register](uploads/Register.png)

## ⚙️ Technology Stack

### Backend
- Python
- Flask
- Flask-SQLAlchemy
- SQLite

### Frontend
- HTML5
- CSS3
- JavaScript
- Bootstrap

### Machine Learning & Data Processing
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- Pandas
- NumPy

### Resume Processing & Integration
- PyMuPDF
- Jooble Job API
- REST API Integration

## 🧠 How CareerPilot AI Works

1. **User Registration:** Users create an account and complete their profile.
2. **Resume Upload:** Users upload their resumes in PDF format.
3. **Resume Processing:** The system extracts text and relevant skills from the uploaded document.
4. **Job Discovery:** The application retrieves job opportunities through external API integration.
5. **Intelligent Matching:** Machine Learning techniques calculate similarity between resume content and job descriptions.
6. **Skill Gap Identification:** The system highlights skills that may need improvement.
7. **Career Management:** Users explore opportunities and maintain their application progress through the tracker.

## 🏗️ Project Structure

```text
CareerPilot-AI/
│
├── agents/
│   ├── __init__.py
│   └── orchestrator.py
│
├── services/
│   ├── __init__.py
│   ├── career_service.py
│   ├── job_api_service.py
│   ├── matching_service.py
│   ├── orchestrator.py
│   └── resume_service.py
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   ├── analysis.html
│   ├── ats.html
│   ├── base.html
│   ├── dashboard.html
│   ├── interview.html
│   ├── jobs.html
│   ├── landing.html
│   ├── login.html
│   ├── matches.html
│   ├── profile.html
│   ├── register.html
│   ├── resume.html
│   ├── skill_gap.html
│   └── tracker.html
│
├── uploads/
│   └── Application screenshots
│
├── app.py
├── extensions.py
├── models.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Installation & Setup

Follow these steps to run CareerPilot AI locally.

### Prerequisites

- Python 3.10 or above
- Git
- VS Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/IshitaSaxena27/CareerPilot-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd CareerPilot-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root and add the required configuration.

```env
SECRET_KEY=your_secret_key
JOOBLE_API_KEY=your_jooble_api_key
```

Use your own API credentials. Never upload your `.env` file to GitHub.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🔐 Security

- Environment variables are used for sensitive configuration.
- API keys and credentials should never be committed to version control.
- User authentication and database management are handled by the application.

## 🎯 Project Objectives

- Simplify the job discovery process.
- Reduce manual effort in identifying relevant job opportunities.
- Help users understand their professional skill gaps.
- Improve resume-job compatibility through Machine Learning.
- Provide a centralized platform for career and application management.

## 🔮 Future Enhancements

- Advanced AI-based resume recommendations.
- Integration with additional job portals.
- Personalized career roadmaps.
- AI-powered mock interview evaluation.
- Automated resume improvement suggestions.
- Advanced job market analytics.
- Email notifications for relevant job opportunities.

## 👩‍💻 Developer

**Ishita Saxena**

B.Tech – CSE - Data Science

GitHub: [@IshitaSaxena27](https://github.com/IshitaSaxena27)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

**CareerPilot AI – Navigate Your Career with Intelligence.**
