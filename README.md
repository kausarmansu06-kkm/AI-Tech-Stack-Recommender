# AI Tech Stack Recommender 

##  Project Overview

AI Tech Stack Recommender is a Python-based recommendation system that suggests suitable career roles based on the skills entered by the user.

The system uses Machine Learning techniques to compare user skills with job-role requirements and recommends the Top 3 matching career options.

##  Objectives

- Accept skills entered by the user.
- Analyse user preferences and skills.
- Compare skills with different job roles.
- Calculate similarity scores.
- Recommend the Top 3 suitable career roles.

##  Technologies Used

- **Programming Language:** Python
- **IDE:** Visual Studio Code
- **Libraries:** Pandas, Scikit-learn
- **Dataset:** CSV file

##  Algorithms Used

### 1. TF-IDF (Term Frequency–Inverse Document Frequency)

TF-IDF converts text data into numerical vectors so that the system can compare skills.

### 2. Cosine Similarity

Cosine Similarity measures how closely the user's skills match the skills required for different job roles.

The system sorts the similarity scores and displays the three highest matches.

## Project Structure

```text
AI_Tech_Stack_Recommender/
│
├── main.py
├── raw_skills.csv
├── requirements.txt
└── README.md
```

##  Installation and Setup

### Step 1: Install Python

Download and install Python from:
https://www.python.org/downloads/

### Step 2: Install Required Libraries

Open the VS Code terminal and execute:

```bash
pip install pandas scikit-learn
```

### Step 3: Run the Project

Execute the following command:

```bash
python main.py
```

### Step 4: Enter Your Skills

Example:

```text
Python, Cloud Computing, Automation
```

##  Sample Output

```text
AI TECH STACK RECOMMENDER

Enter at least 3 skills:
Python, Cloud Computing, Automation

===== TOP 3 RECOMMENDATIONS =====

Job Role: Cloud Engineer
Match Score: 62.22 %

Job Role: DevOps Engineer
Match Score: 22.36 %

Job Role: System Administrator
Match Score: 20.35 %

Recommendation completed successfully!
```

*Note: These are example results from the sample dataset.*

##  Key Features

- Simple and user-friendly interface.
- Skill-based recommendations.
- Automatic similarity calculation.
- Top 3 career recommendations.
- Fast and lightweight execution.

##  Future Enhancements

- Develop a web-based interface using Flask.
- Add more job roles and skills.
- Provide personalised learning paths.
- Include more advanced recommendation techniques.

##  Project Information

**Project Name:** AI Tech Stack Recommender

**Domain:** Artificial Intelligence

**Language:** Python

**Project Type:** AI Recommendation System

##  Conclusion

The AI Tech Stack Recommender demonstrates how Artificial Intelligence techniques can be used to analyse user skills and recommend suitable career opportunities. It uses TF-IDF and Cosine Similarity to identify matching job roles and provide relevant recommendations.

---

**Thank You!** 