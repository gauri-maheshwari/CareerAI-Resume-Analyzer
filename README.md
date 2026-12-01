# CareerAI – AI-Powered Resume Analyzer 🚀

CareerAI is an AI-powered resume analysis platform that helps candidates evaluate their resumes against job descriptions, identify missing skills, calculate resume compatibility scores, and receive personalized AI-driven career recommendations.

🌐 **Live Demo:** https://careerai-frontend-nlxa.onrender.com

## ✨ Features

- **PDF Resume Upload:** Upload your resume in PDF format.
- **Resume Analysis:** Extract and analyze resume content.
- **Job Description Matching:** Compare your resume with a target job description.
- **Skill Matching:** Identify matched and missing skills.
- **Resume Scoring:** Calculate resume compatibility using NLP and machine learning techniques.
- **AI Recommendations:** Generate personalized suggestions using Google Gemini.
- **PDF Report:** Generate a downloadable analysis report.

## 🛠️ Tech Stack

**Frontend**
- Python
- Streamlit

**Backend**
- Python
- FastAPI
- REST API

**AI & Machine Learning**
- Google Gemini API
- Scikit-learn
- TF-IDF
- Cosine Similarity
- NLP

**Other Tools**
- PyMuPDF
- ReportLab
- Git & GitHub
- Render

## 🏗️ Project Architecture

1. User uploads a PDF resume and enters a job description.
2. Streamlit sends the data to the FastAPI backend.
3. The backend extracts resume text and identifies skills.
4. TF-IDF and cosine similarity calculate resume-job description similarity.
5. Skill matching identifies matched and missing skills.
6. Google Gemini generates personalized recommendations.
7. Results are displayed on the frontend, with an option to download a PDF report.

## 📂 Project Structure

```text
CareerAI/
│
├── backend/
│   ├── main.py
│   ├── routes/
│   └── services/
│
├── src/
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── tfidf_vectorizer.py
│   ├── skill_matcher.py
│   ├── score_calculator.py
│   ├── ai_recommendations.py
│   └── gemini_client.py
│
├── app.py
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/gauri-maheshwari/CareerAl-Resume-Analyzer.git
cd CareerAl-Resume-Analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your API key or `.env` file to GitHub.

### 5. Start the FastAPI backend

```bash
python -m uvicorn backend.main:app --reload --port 8000
```

### 6. Start the Streamlit frontend

Open another terminal and run:

```bash
streamlit run streamlit_app.py
```

## 🔒 Privacy & Security

- API credentials are stored in environment variables.
- Resume files are processed temporarily by the backend.
- Temporary PDF files are removed after analysis.

## 👩‍💻 Developer

**Gauri Maheshwari**

- GitHub: https://github.com/gauri-maheshwari
- LinkedIn:https://www.linkedin.com/in/gauri-maheshwari-2605b8331?utm_source=share_via&utm_content=profile&utm_medium=member_ios

---

⭐ If you find this project interesting, consider giving the repository a star!
