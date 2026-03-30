from flask import Flask, render_template, request, redirect, url_for, session
from difflib import SequenceMatcher
from datetime import datetime
import re, os

app = Flask(__name__)
app.secret_key = "aichk_secret_key_2025"


class AnswerChecker:
    def __init__(self):
        self.questions_bank = {
            1: {
                "question": "What is Machine Learning?",
                "category": "Artificial Intelligence",
                "difficulty": "Medium",
                "reference_answer": "Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed. It uses algorithms and statistical models to analyze and draw inferences from patterns in data.",
                "keywords": ["artificial intelligence", "learn", "experience", "algorithms", "data", "patterns", "statistical models", "without programming", "subset"],
                "hint": "Think about how computers learn from data without being told exactly what to do.",
                "max_marks": 5
            },
            2: {
                "question": "Explain the OSI Model and its seven layers.",
                "category": "Computer Networks",
                "difficulty": "Hard",
                "reference_answer": "The OSI model is a seven-layer conceptual networking framework that standardizes communication functions. The layers are: Physical (hardware transmission), Data Link (node-to-node transfer), Network (routing), Transport (end-to-end delivery), Session (managing connections), Presentation (data formatting), and Application (user-facing services).",
                "keywords": ["seven layer", "networking", "physical", "data link", "network layer", "transport", "session", "presentation", "application", "routing", "framework"],
                "hint": "Remember the acronym: Please Do Not Throw Sausage Pizza Away.",
                "max_marks": 5
            },
            3: {
                "question": "What is Database Normalization? Explain its normal forms.",
                "category": "Database Management",
                "difficulty": "Hard",
                "reference_answer": "Database normalization is the process of organizing data to reduce redundancy and improve data integrity. It involves dividing tables and establishing relationships. The normal forms include 1NF (atomic values), 2NF (no partial dependency), 3NF (no transitive dependency), and BCNF (every determinant is a candidate key).",
                "keywords": ["redundancy", "data integrity", "tables", "relationships", "1NF", "2NF", "3NF", "atomic", "dependency", "candidate key", "normalization"],
                "hint": "Think about how we organize data to avoid repetition and maintain consistency.",
                "max_marks": 5
            },
            4: {
                "question": "Define Object-Oriented Programming and its four core principles.",
                "category": "Programming Paradigms",
                "difficulty": "Medium",
                "reference_answer": "Object-oriented programming is a programming paradigm based on objects that contain data and methods. The four core principles are: Encapsulation (bundling data and methods), Inheritance (deriving properties from parent class), Polymorphism (objects taking multiple forms), and Abstraction (hiding implementation complexity).",
                "keywords": ["paradigm", "objects", "encapsulation", "inheritance", "polymorphism", "abstraction", "methods", "class", "data hiding", "reusability"],
                "hint": "Think about the four pillars: APIE - Abstraction, Polymorphism, Inheritance, Encapsulation.",
                "max_marks": 5
            },
            5: {
                "question": "What is Cloud Computing? Describe its service models.",
                "category": "Cloud Technologies",
                "difficulty": "Medium",
                "reference_answer": "Cloud computing is the delivery of computing services over the internet, including storage, processing, and applications. The three service models are: IaaS (Infrastructure as a Service - provides virtualized hardware), PaaS (Platform as a Service - provides development environment), and SaaS (Software as a Service - provides ready-to-use applications).",
                "keywords": ["internet", "storage", "IaaS", "PaaS", "SaaS", "infrastructure", "platform", "software", "service", "virtualized", "on-demand"],
                "hint": "Think about the three service models and what they each provide to users.",
                "max_marks": 5
            },
            6: {
                "question": "Explain the concept of Operating System Process Scheduling.",
                "category": "Operating Systems",
                "difficulty": "Hard",
                "reference_answer": "Process scheduling is the OS activity of selecting which process gets CPU time. Key algorithms include FCFS (First Come First Served), SJF (Shortest Job First), Round Robin (time quantum allocation), and Priority Scheduling. The CPU scheduler manages the ready queue and context switches between processes to maximize CPU utilization.",
                "keywords": ["CPU", "process", "scheduling", "FCFS", "round robin", "priority", "SJF", "context switch", "ready queue", "algorithm", "utilization"],
                "hint": "Consider how an OS decides which process gets to use the CPU and when.",
                "max_marks": 5
            },
            7: {
                "question": "What is the difference between TCP and UDP protocols?",
                "category": "Computer Networks",
                "difficulty": "Medium",
                "reference_answer": "TCP (Transmission Control Protocol) is a connection-oriented, reliable protocol that guarantees delivery through acknowledgments, flow control, and error checking. UDP (User Datagram Protocol) is connectionless and unreliable, offering faster transmission without guaranteed delivery. TCP is used for web browsing and email; UDP for video streaming and gaming.",
                "keywords": ["TCP", "UDP", "connection-oriented", "connectionless", "reliable", "acknowledgment", "flow control", "error checking", "faster", "streaming"],
                "hint": "Think about when you need guaranteed delivery versus speed.",
                "max_marks": 5
            },
            8: {
                "question": "Describe the concept of Recursion with an example.",
                "category": "Data Structures & Algorithms",
                "difficulty": "Medium",
                "reference_answer": "Recursion is a programming technique where a function calls itself to solve smaller instances of the same problem. It requires a base case to terminate and a recursive case that moves toward the base case. Classic examples include factorial calculation (n! = n × (n-1)!) and Fibonacci sequence. Recursion can replace iterative loops and simplifies complex problems.",
                "keywords": ["function calls itself", "base case", "recursive case", "factorial", "fibonacci", "stack", "terminate", "smaller instances", "self-referential"],
                "hint": "Think about a function that solves a problem by solving smaller versions of itself.",
                "max_marks": 5
            },
            9: {
                "question": "What is SQL? Explain JOIN operations.",
                "category": "Database Management",
                "difficulty": "Medium",
                "reference_answer": "SQL (Structured Query Language) is a standardized language for managing relational databases. JOIN operations combine rows from two or more tables: INNER JOIN returns matching rows, LEFT JOIN returns all left table rows, RIGHT JOIN returns all right table rows, and FULL OUTER JOIN returns all rows from both tables where there is a match in either table.",
                "keywords": ["structured query language", "relational", "INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "FULL OUTER JOIN", "tables", "matching rows", "combine", "database"],
                "hint": "Think about how we combine data from multiple tables based on related columns.",
                "max_marks": 5
            },
            10: {
                "question": "Explain Cybersecurity concepts: CIA Triad.",
                "category": "Cybersecurity",
                "difficulty": "Easy",
                "reference_answer": "The CIA Triad is a foundational cybersecurity model consisting of three principles: Confidentiality (ensuring information is accessible only to authorized users), Integrity (maintaining accuracy and completeness of data), and Availability (ensuring systems and data are accessible when needed). These three principles guide security policies and frameworks.",
                "keywords": ["confidentiality", "integrity", "availability", "authorized", "accuracy", "accessible", "security", "triad", "information", "framework"],
                "hint": "CIA stands for Confidentiality, Integrity, and Availability.",
                "max_marks": 5
            }
        }

    def preprocess_text(self, text):
        text = re.sub(r"[^\w\s]", "", text.lower())
        return " ".join(text.split())

    def calculate_keyword_score(self, user_answer, keywords):
        user_processed = self.preprocess_text(user_answer)
        matched = []
        missed = []
        for kw in keywords:
            if self.preprocess_text(kw) in user_processed:
                matched.append(kw)
            else:
                missed.append(kw)
        pct = (len(matched) / len(keywords)) * 100 if keywords else 0
        return matched, missed, pct

    def calculate_similarity(self, ref, user):
        return SequenceMatcher(None, self.preprocess_text(ref), self.preprocess_text(user)).ratio() * 100

    def evaluate_answer(self, qid, user_answer):
        q = self.questions_bank[qid]
        if len(user_answer.strip()) < 10:
            return {
                "question": q["question"],
                "category": q["category"],
                "difficulty": q["difficulty"],
                "score": 0,
                "max_marks": q["max_marks"],
                "feedback": "Answer too short to evaluate.",
                "feedback_level": "fail",
                "matched_keywords": [],
                "missed_keywords": q["keywords"],
                "total_keywords": len(q["keywords"]),
                "similarity": 0,
                "combined_score": 0,
                "reference_answer": q["reference_answer"],
                "keyword_pct": 0,
            }

        matched_kw, missed_kw, kw_pct = self.calculate_keyword_score(user_answer, q["keywords"])
        sim = self.calculate_similarity(q["reference_answer"], user_answer)
        combined = (kw_pct * 0.6) + (sim * 0.4)

        if combined >= 80:
            marks, fb, level = 5, "Excellent! You've covered all key concepts with great clarity.", "excellent"
        elif combined >= 60:
            marks, fb, level = 4, "Very Good! Most key concepts are present. A bit more detail would make it perfect.", "good"
        elif combined >= 40:
            marks, fb, level = 3, "Good. Core concepts are there, but several important points are missing.", "average"
        elif combined >= 20:
            marks, fb, level = 2, "Fair. You've touched on the topic but missed many important concepts.", "poor"
        elif combined >= 10:
            marks, fb, level = 1, "Needs Improvement. Most key concepts are missing from your answer.", "poor"
        else:
            marks, fb, level = 0, "Insufficient. The answer does not address the question adequately.", "fail"

        return {
            "question": q["question"],
            "category": q["category"],
            "difficulty": q["difficulty"],
            "score": marks,
            "max_marks": q["max_marks"],
            "feedback": fb,
            "feedback_level": level,
            "matched_keywords": matched_kw,
            "missed_keywords": missed_kw,
            "total_keywords": len(q["keywords"]),
            "similarity": round(sim, 1),
            "combined_score": round(combined, 1),
            "reference_answer": q["reference_answer"],
            "keyword_pct": round(kw_pct, 1),
        }


checker = AnswerChecker()
TOTAL_QUESTIONS = len(checker.questions_bank)


@app.route("/")
def home():
    session.clear()
    return render_template("index.html", mode=None, year=datetime.now().year, total=TOTAL_QUESTIONS)


@app.route("/start", methods=["POST"])
def start():
    mode = request.form["mode"]
    session["mode"] = mode
    session["qid"] = 1
    session["results"] = []
    if mode == "custom":
        return render_template("index.html", mode="custom_time", year=datetime.now().year, total=TOTAL_QUESTIONS)
    return redirect(url_for("question"))


@app.route("/custom_time", methods=["POST"])
def custom_time():
    session["custom_limit"] = int(request.form["limit"])
    return redirect(url_for("question"))


@app.route("/question", methods=["GET", "POST"])
def question():
    qid = session.get("qid", 1)
    mode = session.get("mode")
    results = session.get("results", [])

    if request.method == "POST":
        answer = request.form.get("answer", "")
        result = checker.evaluate_answer(qid, answer)
        results.append(result)
        session["results"] = results
        session["last_result"] = result
        return render_template("index.html", mode=mode, result=result, qid=qid,
                               year=datetime.now().year, total=TOTAL_QUESTIONS,
                               show_hint=checker.questions_bank[qid].get("hint", ""))

    qdata = checker.questions_bank.get(qid)
    if not qdata:
        return redirect(url_for("final_results"))

    time_limit = None
    if mode == "timed":
        time_limit = 90
    elif mode == "custom":
        time_limit = session.get("custom_limit", 60)

    return render_template("index.html", mode=mode, show_question=True, qid=qid,
                           question=qdata["question"], category=qdata["category"],
                           difficulty=qdata["difficulty"],
                           hint=qdata.get("hint", ""),
                           time_limit=time_limit,
                           year=datetime.now().year, total=TOTAL_QUESTIONS)


@app.route("/next", methods=["POST"])
def next_question():
    qid = session.get("qid", 1) + 1
    session["qid"] = qid
    if qid > TOTAL_QUESTIONS:
        return redirect(url_for("final_results"))
    return redirect(url_for("question"))


@app.route("/final_results")
def final_results():
    results = session.get("results", [])
    total_score = sum(r["score"] for r in results)
    total_max = sum(r["max_marks"] for r in results)
    percentage = round((total_score / total_max * 100), 1) if total_max else 0

    if percentage >= 90:
        grade, grade_desc = "A+", "Outstanding"
    elif percentage >= 80:
        grade, grade_desc = "A", "Excellent"
    elif percentage >= 70:
        grade, grade_desc = "B+", "Very Good"
    elif percentage >= 60:
        grade, grade_desc = "B", "Good"
    elif percentage >= 50:
        grade, grade_desc = "C", "Average"
    elif percentage >= 40:
        grade, grade_desc = "D", "Below Average"
    else:
        grade, grade_desc = "F", "Fail"

    # Category breakdown
    cat_scores = {}
    for r in results:
        cat = r["category"]
        if cat not in cat_scores:
            cat_scores[cat] = {"score": 0, "max": 0}
        cat_scores[cat]["score"] += r["score"]
        cat_scores[cat]["max"] += r["max_marks"]

    return render_template("index.html", final=True, total_score=total_score,
                           total_max=total_max, percentage=percentage, grade=grade,
                           grade_desc=grade_desc, results=results, cat_scores=cat_scores,
                           year=datetime.now().year, total=TOTAL_QUESTIONS)


if __name__ == "__main__":
    print("🚀 AI Answer Checker running on http://127.0.0.1:5000")
    app.run(debug=False)
