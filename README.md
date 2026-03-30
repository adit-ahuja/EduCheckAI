# EduCheck AI — Intelligent Examination System

An AI-powered answer evaluation web application built for academic use. Students answer Computer Science questions and receive instant, detailed feedback powered by NLP-based scoring.

---

## Features

- **10 Questions** across 6 CS domains — AI, Networks, OS, DBMS, DSA, Cybersecurity
- **3 Exam Modes** — Practice, Timed (90s), and Custom Timed
- **NLP Scoring Engine** — keyword matching + content similarity (SequenceMatcher)
- **Detailed Feedback** — matched/missed keywords, similarity %, combined score
- **Reference Answers** — shown after each submission for learning
- **Hints** — optional hints available per question
- **Final Analytics** — grade, percentage, category-wise breakdown, question summary table
- **Professional UI** — responsive, college-grade design

---

## Tech Stack

| Layer     | Technology                        |
|-----------|-----------------------------------|
| Backend   | Python 3, Flask                   |
| Scoring   | `difflib.SequenceMatcher`, Regex  |
| Frontend  | Jinja2, HTML5, CSS3 (vanilla)     |
| Fonts     | Playfair Display, DM Sans (Google)|

---

## Project Structure

```
educheck-ai/
├── app.py               # Flask app — routes, scoring logic, question bank
├── requirements.txt     # Python dependencies
├── .gitignore
├── README.md
├── templates/
│   └── index.html       # Jinja2 template (all views in one file)
└── static/
    └── style.css        # Full stylesheet
```

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/your-username/educheck-ai.git
cd educheck-ai
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python app.py
```

Visit **http://127.0.0.1:5000** in your browser.

---

## Scoring Algorithm

Each answer is evaluated using two signals:

| Signal              | Weight | Method                              |
|---------------------|--------|-------------------------------------|
| Keyword Match       | 60%    | Checks presence of key concept terms|
| Content Similarity  | 40%    | `SequenceMatcher` ratio vs reference|

**Combined Score → Marks:**

| Score Range | Marks | Feedback          |
|-------------|-------|-------------------|
| ≥ 80%       | 5/5   | Excellent         |
| ≥ 60%       | 4/5   | Very Good         |
| ≥ 40%       | 3/5   | Good              |
| ≥ 20%       | 2/5   | Fair              |
| ≥ 10%       | 1/5   | Needs Improvement |
| < 10%       | 0/5   | Insufficient      |

---

## Question Domains

| # | Topic                        | Category                    | Difficulty |
|---|------------------------------|-----------------------------|------------|
| 1 | Machine Learning             | Artificial Intelligence     | Medium     |
| 2 | OSI Model                    | Computer Networks           | Hard       |
| 3 | Database Normalization       | Database Management         | Hard       |
| 4 | Object-Oriented Programming  | Programming Paradigms       | Medium     |
| 5 | Cloud Computing              | Cloud Technologies          | Medium     |
| 6 | Process Scheduling           | Operating Systems           | Hard       |
| 7 | TCP vs UDP                   | Computer Networks           | Medium     |
| 8 | Recursion                    | Data Structures & Algorithms| Medium     |
| 9 | SQL and JOIN Operations      | Database Management         | Medium     |
|10 | CIA Triad                    | Cybersecurity               | Easy       |

---

## License

This project is for educational purposes.
