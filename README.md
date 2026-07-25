# 🤖 AI Resume Screening Agent

An AI-powered Resume Screening Agent that automatically analyzes resumes, compares them with a Job Description, calculates ATS scores, ranks candidates, and generates intelligent hiring recommendations using Large Language Models (LLMs).

---

##  Features

-  Upload multiple resumes
-  Upload Job Description
-  AI-powered resume analysis
-  ATS Score calculation
-  Candidate ranking
-  LLM-based hiring recommendations
-  Resume similarity matching
-  Export results to CSV
-  Export results to JSON
-  Interactive Streamlit dashboard

---

##  Technologies Used

- Python
- Streamlit
- spaCy
- Sentence Transformers
- Scikit-learn
- Groq LLM API
- pdfplumber
- python-docx
- Pandas

---

## 📂 Project Structure

```text
AI-Resume-Screening-Agent/
│
├── app.py
├── logger.py
├── data/
├── parser/
├── extractor/
├── embedding/
├── llm/
├── ranking/
├── export/
├── logs/
├── venv/
├── requirements.txt
└── README.md
```


##  Installation

###  Clone the Repository

```bash
git clone https://github.com/krishna9663/AI-Resume-Screening-Agent.git

cd AI-Resume-Screening-Agent
```


### Create a Virtual Environment

```bash
python -m venv venv
```


###  Activate the Virtual Environment (Windows)

```bash
venv\Scripts\activate
```
### macOS / Linux

```bash
source venv/bin/activate
```


###  Install Dependencies

```bash
pip install -r requirements.txt
```


###  Create a `.env` File

Create a file named `.env` in the project root:

in the .env file paste your key

```env
GROQ_API_KEY=your_groq_api_key_here
```

### Load a key

```bash
pip install python-dotenv
```




###  Run the Application

```bash
streamlit run app.py
```


##  How to Use

1. Launch the application using Streamlit.
2. Upload one or more resumes (PDF, DOCX, or TXT).
3. Upload the Job Description.
4. Click **Analyze Candidates**.
5. Review ATS scores, similarity scores, AI analysis, and candidate rankings.
6. Export results as CSV or JSON if needed.



##  Application Screenshots

### Home Screen

![Home](screenshots/Home_page.png)

![Home](screenshots/Upload_files.png)

---

### Candidate Analysis

![Analysis](screenshots/Analysis(1).png)

![Analysis](screenshots/Analysis(2).png)

---

### Export Results

![Export](screenshots/Export.png)



##  Project Architecture

```text
User
   │
   ▼
Streamlit UI
   │
   ▼
Resume Parser
   │
   ▼
Information Extraction
   │
   ▼
Similarity Engine
   │
   ▼
ATS Score Calculation
   │
   ▼
Groq LLM Analysis
   │
   ▼
Candidate Ranking
   │
   ▼
CSV / JSON Export
```


##  Future Improvements

- User authentication
- Database integration
- Resume history
- Email candidate reports
- Interview scheduling
- Multi-language resume support
- Docker deployment
- Cloud hosting


## 👨‍💻 Author

**Krishna**

Graduate (2026)

AI & Python Developer

GitHub: https://github.com/krishna9663

LinkedIn: https://linkedin.com/in/krishna663

