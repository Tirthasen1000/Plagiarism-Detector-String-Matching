# 🔍 Plagiarism Detector Using String Matching Algorithms

A Data Structures & Algorithms (DSA) project that detects plagiarism between text documents using classical string matching algorithms such as **Naive String Matching**, **Knuth-Morris-Pratt (KMP)**, and **Rabin-Karp**.

The project compares documents, identifies matching content, calculates similarity scores, and generates plagiarism reports using efficient pattern matching techniques.

---

## 🚀 Project Overview

Plagiarism detection is widely used in:

* Educational Institutions
* Universities
* Research Organizations
* Publishing Platforms
* Content Management Systems
* EdTech Platforms

This project demonstrates how string matching algorithms can be applied to detect copied content between documents.

---

## 🎯 Problem Statement

Manual plagiarism checking becomes difficult when handling large volumes of assignments, reports, and research papers.

The objective of this project is to automate plagiarism detection by:

* Reading text documents
* Cleaning and preprocessing text
* Detecting matching content
* Calculating similarity percentage
* Generating plagiarism reports

---

## ✨ Features

✅ Document Comparison

✅ Text Preprocessing

✅ Similarity Score Calculation

✅ Matched Sentence Detection

✅ Report Generation

✅ Naive String Matching

✅ KMP Algorithm

✅ Rabin-Karp Algorithm

✅ Pattern Matching Demonstration

✅ Command Line Interface (CLI)

---

## 🧠 DSA Concepts Used

| Concept            | Purpose                |
| ------------------ | ---------------------- |
| Strings            | Text Processing        |
| Arrays / Lists     | Token Storage          |
| Sets               | Similarity Calculation |
| Hashing            | Rabin-Karp Algorithm   |
| Sliding Window     | Rolling Hash           |
| Prefix Array (LPS) | KMP Algorithm          |
| File Handling      | Document Processing    |
| Pattern Matching   | Plagiarism Detection   |

---

## ⚙️ Algorithms Implemented

### 1️⃣ Naive String Matching

Compares the pattern with every possible position in the text.

**Time Complexity**

```text
O(n × m)
```

---

### 2️⃣ Knuth-Morris-Pratt (KMP)

Uses a Longest Prefix Suffix (LPS) array to avoid redundant comparisons.

**Time Complexity**

```text
O(n + m)
```

---

### 3️⃣ Rabin-Karp

Uses rolling hash functions for efficient pattern matching.

**Average Time Complexity**

```text
O(n + m)
```

---

## 📂 Project Structure

```text
Plagiarism-Detector-String-Matching/
│
├── documents/
│   ├── original.txt
│   └── submitted.txt
│
├── images/
│   ├── Folder_structure.png
│   ├── original.txt.png
│   ├── submitted.txt.png
│   ├── Terminal_output.png
│   └── report.txt.png
│
├── outputs/
│   └── report.txt
│
├── main.py
├── README.md
└── requirements.txt
```

---

## 🔄 Project Workflow

```text
Original Document
        │
        ▼
Submitted Document
        │
        ▼
File Reader
        │
        ▼
Text Preprocessing
        │
        ▼
Tokenization
        │
        ▼
String Matching
(Naive / KMP / Rabin-Karp)
        │
        ▼
Similarity Calculation
        │
        ▼
Matched Content Detection
        │
        ▼
Report Generation
```

---

## 🛠️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Plagiarism-Detector-String-Matching.git
```

### Move into Project Directory

```bash
cd Plagiarism-Detector-String-Matching
```

### Install Requirements

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Project

```bash
python main.py
```

---

## 📊 Sample Output

```text
============================================================
PLAGIARISM DETECTOR USING STRING MATCHING
============================================================

Similarity Score:
68.42%

Matched Sentences:

• Artificial Intelligence has transformed the way modern software systems operate
• Data Structures and Algorithms form the foundation of efficient software development
• String matching algorithms are widely used in text processing applications

Report Saved: outputs/report.txt

Algorithm Demonstration

Pattern Used: 'artificial intelligence'

Naive Match Positions: [0, 280]
KMP Match Positions: [0, 280]
Rabin-Karp Match Positions: [0, 280]

Naive Matches Found: 2
KMP Matches Found: 2
Rabin-Karp Matches Found: 2
```

---

## 📸 Project Screenshots

### Project Structure

![Project Structure](images/Folder_structure.png)

---

### Original Document

![Original Document](images/original.txt.png)

---

### Submitted Document

![Submitted Document](images/submitted.txt.png)

---

### Terminal Output

![Terminal Output](images/Terminal_output.png)

---

### Generated Report

![Generated Report](images/report.txt.png)

---

## 📄 Generated Report

The application automatically generates a report file:

```text
outputs/report.txt
```

The report contains:

* Similarity Percentage
* Matched Sentences
* Plagiarism Analysis Results

---

## 📈 Learning Outcomes

Through this project I learned:

* String Matching Algorithms
* KMP Algorithm
* Rabin-Karp Algorithm
* Hashing Techniques
* Sliding Window Concepts
* Similarity Detection
* Text Processing
* File Handling in Python
* Algorithm Analysis
* DSA-Based Problem Solving

---

## 🔮 Future Enhancements

* PDF Document Support
* Multi-Document Comparison
* GUI Interface
* Web-Based Dashboard
* Highlight Matched Text
* NLP-Based Similarity Detection
* TF-IDF Similarity Analysis
* Semantic Plagiarism Detection

---

## 👨‍💻 Author

**Tirtha Sen**

Data Structures & Algorithms Project

Built using Python and Classical String Matching Algorithms.
