# 📄 AI Resume Screening Application

An AI-powered Resume Screening Application built using FastAPI, Streamlit, and Groq.

This application automates the resume screening workflow by extracting information from uploaded resumes, analyzing job descriptions, and evaluating candidate-job fit with selection decisions and feedback.

---

## 🚀 Features

✅ Upload Resume PDFs  
✅ Extract Candidate Information using AI  
✅ Analyze Job Descriptions  
✅ Match Candidate Skills with Job Requirements  
✅ Generate Selection / Rejection Decision  
✅ Display Feedback and Skill Match Percentage  
✅ Interactive Streamlit UI  

---

## 🛠 Tech Stack

### Backend
- FastAPI
- Python

### AI Integration
- Groq API
- LLM (Llama 3.1)

### Frontend
- Streamlit

### PDF Processing
- PyPDF2

---

## 📂 Project Structure

```plaintext
agentic-resume-screening-main
│
├── app
│   ├── main.py
│   ├── parsepdf.py
│   ├── prompts.py
│   └── agents
│       ├── resume_extractor_agent.py
│       ├── jd_extractor_agent.py
│       └── candidate_evaluation_agent.py
│
├── resources
│   └── job_description.pdf
│
├── ui
│   └── app.py
│
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Installation

Clone repository:

```bash
git clone https://github.com/YOUR_USERNAME/agentic-resume-screening.git
```

Move into project:

```bash
cd agentic-resume-screening
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create `.env`

```env
GROQ_API_KEY=your_api_key
```

---

## ▶️ Run Backend

```bash
uvicorn app.main:app --reload --port 8001
```

Backend:

```text
http://localhost:8001/docs
```

---

## ▶️ Run Frontend

Open new terminal:

```bash
cd ui
streamlit run app.py
```

Frontend:

```text
http://localhost:8501
```

---

## 🔄 Workflow

```plaintext
Upload Resume
     ↓
Extract Resume Data
     ↓
Parse Job Description
     ↓
Evaluate Candidate
     ↓
Generate Decision
     ↓
Display Result
```

---

## 📊 Sample Output

```json
{
  "candidate_status": "Selected",
  "reason": "Skills matched with JD requirements",
  "skill_match_percentage": 82
}
