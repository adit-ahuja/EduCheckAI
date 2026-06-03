# EduCheckAI — Intelligent Examination System

An AI-powered answer evaluation web app built for academic use. Students answer Computer Science questions and receive instant, granular feedback — keyword coverage, content similarity scores, matched and missed concept tags, and a reference answer — all without any external AI API. The entire scoring engine runs on Python's standard library.

Built with Flask and a single-file Jinja2 frontend. No database, no JavaScript framework, no build step.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0+-000000?logo=flask&logoColor=white)

---

## Features

- **3 exam modes** — Practice (no timer), Timed (fixed 90 seconds/question), and Custom (10–300 seconds/question, user-defined)
- **Auto-submit on timer expiry** — when time runs out in timed or custom mode, the answer form submits automatically
- **Live word counter** — updates as the student types
- **Visual timer ring** — SVG countdown ring turns urgent (red pulse) at ≤ 10 seconds remaining
- **Per-answer feedback** — marks out of 5, feedback label, keyword match bar, content similarity bar, combined score bar, matched/missed keyword tags, and a collapsible reference answer
- **Progress tracking** — progress bar and dot-trail across all 10 questions throughout the session
- **Final analytics** — letter grade (A+ to F), percentage, category-wise score breakdown, and a full question summary table
- **10 questions across 6 CS domains** — see the [Question Bank](#question-bank) below
- **Zero external dependencies beyond Flask** — scoring uses `difflib.SequenceMatcher` and `re` from the Python standard library; no API keys required

---

## Tech Stack

| Layer | Tech |
|---|---|
| Backend | Python 3.8+, Flask 3.0 |
| Scoring | `difflib.SequenceMatcher`, `re` (stdlib only) |
| Session state | Flask server-side sessions (cookie-backed) |
| Frontend | Jinja2 templates, HTML5, vanilla CSS, vanilla JS |
| Fonts | Playfair Display, DM Sans (Google Fonts) |

---

## Project Structure

```
EduCheckAI/
├── app.py               # Flask app — routes, AnswerChecker class, question bank
├── requirements.txt     # Single dependency: flask>=3.0.0
├── .gitignore
├── templates/
│   └── index.html       # All views in one Jinja2 file (home, question, result, final)
└── static/
    └── style.css        # Full stylesheet (~700 lines)
```

All application logic — the question bank, the scoring engine, and all route handlers — lives in `app.py`. The template renders five distinct views controlled by Jinja2 conditionals (`mode == None`, `show_question`, `result`, `final`, `custom_time`).

---

## Local Setup

### 1. Clone and enter the directory

```bash
git clone https://github.com/your-username/EduCheckAI.git
cd EduCheckAI
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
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

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

> **Production note:** `app.run(debug=False)` is already set. For a proper production deploy, run with Gunicorn: `gunicorn app:app`. Change `app.secret_key` to a long random string before deploying publicly — the hardcoded key in the repo is for development only.

---

## How It Works

### Application flow

```
Home (mode select)
    │
    ├─ Practice → /question (GET, no timer)
    ├─ Timed    → /question (GET, 90s timer)
    └─ Custom   → /custom_time (set seconds) → /question (GET, custom timer)
                                │
                         /question (POST, answer submitted or timer expired)
                                │
                         Result view (per-question feedback)
                                │
                         /next → next question or /final_results
```

Session state stored in Flask's cookie-backed session:

| Key | Value |
|-----|-------|
| `mode` | `"practice"` \| `"timed"` \| `"custom"` |
| `qid` | Current question number (1–10) |
| `results` | List of all evaluated answer dicts so far |
| `last_result` | Most recent evaluation result |
| `custom_limit` | Seconds per question (custom mode only) |

### Scoring algorithm

Each submitted answer is evaluated by `AnswerChecker.evaluate_answer()` using two independent signals:

**1. Keyword score (60% weight)**

The answer is lowercased and stripped of punctuation, then checked for the presence of each keyword phrase from the question's keyword list. The keyword score is the percentage of keywords found.

**2. Content similarity (40% weight)**

`difflib.SequenceMatcher` computes the longest common subsequence ratio between the preprocessed reference answer and the preprocessed student answer, expressed as a percentage.

**Combined score** = `(keyword_pct × 0.60) + (similarity_pct × 0.40)`

Answers shorter than 10 characters receive 0 marks without further evaluation.

| Combined Score | Marks | Feedback Label |
|---------------|-------|----------------|
| ≥ 80% | 5 / 5 | Excellent |
| ≥ 60% | 4 / 5 | Very Good |
| ≥ 40% | 3 / 5 | Good |
| ≥ 20% | 2 / 5 | Fair |
| ≥ 10% | 1 / 5 | Needs Improvement |
| < 10% | 0 / 5 | Insufficient |

### Final grade scale

| Percentage | Grade | Description |
|-----------|-------|-------------|
| ≥ 90% | A+ | Outstanding |
| ≥ 80% | A | Excellent |
| ≥ 70% | B+ | Very Good |
| ≥ 60% | B | Good |
| ≥ 50% | C | Average |
| ≥ 40% | D | Below Average |
| < 40% | F | Fail |

---

## Question Bank

All 10 questions are defined as a Python dict in `AnswerChecker.questions_bank` inside `app.py`. Each entry includes a reference answer, a keyword list (used for scoring), a hint, a difficulty rating, and a category tag.

| # | Question | Category | Difficulty | Keywords |
|---|----------|----------|-----------|---------|
| 1 | What is Machine Learning? | Artificial Intelligence | Medium | 9 |
| 2 | Explain the OSI Model and its seven layers | Computer Networks | Hard | 11 |
| 3 | What is Database Normalization? Explain its normal forms | Database Management | Hard | 11 |
| 4 | Define OOP and its four core principles | Programming Paradigms | Medium | 10 |
| 5 | What is Cloud Computing? Describe its service models | Cloud Technologies | Medium | 11 |
| 6 | Explain OS Process Scheduling | Operating Systems | Hard | 11 |
| 7 | Difference between TCP and UDP | Computer Networks | Medium | 10 |
| 8 | Describe Recursion with an example | Data Structures & Algorithms | Medium | 9 |
| 9 | What is SQL? Explain JOIN operations | Database Management | Medium | 10 |
| 10 | Explain the CIA Triad | Cybersecurity | Easy | 10 |

To add or edit questions, modify the `questions_bank` dict in `app.py`. Each entry must follow this structure:

```python
11: {
    "question": "Your question text",
    "category": "Category Name",
    "difficulty": "Easy" | "Medium" | "Hard",
    "reference_answer": "The ideal answer text used for similarity scoring.",
    "keywords": ["keyword one", "keyword two", ...],
    "hint": "A hint shown on request.",
    "max_marks": 5
}
```

The total question count is derived automatically from `len(checker.questions_bank)`, so the progress bar, dot-trail, and all route logic update without any other changes.

---

## Routes

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Home — clears session, renders mode selection |
| `POST` | `/start` | Initialises session with chosen mode; redirects to `/question` (or `/custom_time` for custom mode) |
| `POST` | `/custom_time` | Saves custom time limit to session; redirects to `/question` |
| `GET` | `/question` | Renders the current question with optional timer |
| `POST` | `/question` | Evaluates the submitted answer; renders per-question result |
| `POST` | `/next` | Advances `qid`; redirects to `/question` or `/final_results` |
| `GET` | `/final_results` | Renders grade, percentage, and category breakdown |

---

## Deployment

### Render (recommended free option)

1. Push the repo to GitHub.
2. Create a new **Web Service** on [render.com](https://render.com).
3. **Build command:** `pip install -r requirements.txt`
4. **Start command:** `gunicorn app:app`
5. Add `gunicorn` to `requirements.txt` (or a separate `Procfile`: `web: gunicorn app:app`).
6. Set the environment variable `SECRET_KEY` and update `app.secret_key` in `app.py` to read from it:

```python
app.secret_key = os.environ.get("SECRET_KEY", "fallback_dev_key")
```

### Railway / Heroku

Same as Render — `gunicorn app:app` as the start command, `SECRET_KEY` as an environment variable.
