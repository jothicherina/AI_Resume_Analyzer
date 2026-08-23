# AI Resume Analyzer and Job Recommendation System

## 1. Project Description

The **AI Resume Analyzer and Job Recommendation System** is a web-based application developed using Python and Streamlit. The main purpose of this project is to analyze a user's resume and provide useful career-related information.

The system extracts the text from an uploaded resume, identifies the skills present in the resume, compares those skills with different job roles, and recommends suitable jobs. It also allows the user to select a target job role and find the skills that are missing for that role. Based on the missing skills, the system provides a personalized learning roadmap.

This project helps students and job seekers understand their current skills, identify suitable career opportunities, and know what skills they need to improve.


## 2. Main Features

The main features of the application are:

- 📄 Upload resumes in PDF and DOCX formats
- 📝 Extract text from uploaded resumes
- 🧹 Clean and preprocess the extracted resume text
- 🔍 Detect relevant skills from resumes
- 📂 Categorize detected skills into different categories
- 💼 Compare resume skills with available job roles
- 📊 Calculate job match scores for different job roles
- 🏆 Display the top 3 recommended job roles
- 🎯 Allow users to select a target job role
- 🔎 Perform skill gap analysis
- ⚠️ Identify missing or required skills
- 🗺️ Generate a personalized learning roadmap
- 🖥️ Display results through an interactive Streamlit web interface
- 🛡️ Handle resumes with different skill sets without crashing


## 3. Technologies Used

### Programming Language

* Python

### Libraries and Frameworks

* Streamlit
* Pandas
* NumPy
* PyPDF2
* python-docx

### Data Files

* `skill_dictionary.csv`
* `job_roles.csv`

### Development Tool

* Visual Studio Code


## 4. Project Structure

The project is organized into different files and folders. Each file has a specific purpose.


4. Project Structure

The project is organized into different files and folders. Each file has a specific purpose.

```text
ai_resume_analyzer/
│
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── skill_dictionary.csv
│   └── job_roles.csv
│
├── reports/
│   └── diagrams/
│       └── workflow.png
│
├── sample_resumes/
│   ├── data_analyst_resume.pdf
│   ├── ai_ml_resume.pdf
│   └── sample_resume.pdf
│
└── tests/
    └── test_cases.csv
```

### Description of Important Files

* **`app.py`** – Main Streamlit application that connects all the modules and displays the user interface.
* **`resume_parser.py`** – Extracts text from uploaded PDF and DOCX resumes.
* **`text_cleaner.py`** – Cleans and processes the extracted resume text.
* **`skill_extractor.py`** – Identifies skills from the resume.
* **`job_matcher.py`** – Compares the detected skills with the required skills for different job roles and calculates match scores.
* **`roadmap_generator.py`** – Generates a learning roadmap based on the missing skills.
* **`skill_dictionary.csv`** – Contains the skills and their categories.
* **`job_roles.csv`** – Contains the available job roles and their required skills.
* **`test_cases.csv`** – Contains the test cases and testing results.
* **`sample_resumes/`** – Contains sample resumes used for testing the application.


## 5. Installation

### Step 1: Install Python

Install Python on your computer if it is not already installed.

### Step 2: Open the Project

Open the `ai_resume_analyzer` project folder in Visual Studio Code.

### Step 3: Open the Terminal

In Visual Studio Code, open:

**Terminal → New Terminal**

Make sure the terminal is opened inside the project folder.

### Step 4: Create a Virtual Environment

Open the VS Code terminal and run:

python -m venv venv


### Step 5: Activate the Virtual Environment

For Windows PowerShell:

\venv\Scripts\Activate.ps1

After activation, the terminal should show:

(venv)


### Step 6: Install Required Libraries

Run:

pip install -r requirements.txt

The required Python libraries will be installed.


## 6. How to Run the Application

After activating the virtual environment, run:

streamlit run app.py

After running the command, Streamlit will provide a local URL.

Usually, it will be:

http://localhost:8501

Open this URL in a web browser. The AI Resume Analyzer webpage will then appear.


## 7. How to Use the Application

### Step 1: Upload a Resume

Click the **Browse files** button. Select a PDF or DOCX resume from your computer.

For example, choose `data_analyst_resume.pdf` from the `sample_resumes` folder.

### Step 2: View Extracted Resume Text

After uploading the resume, the application extracts and displays the resume text.

### Step 3: View Detected Skills

The application identifies the skills present in the resume and displays them.

### Step 4: View Job Match Scores

The system compares the detected skills with the required skills for different job roles. Then it displays the match scores.

### Step 5: View Top 3 Recommended Jobs

The application displays the three job roles that have the highest matching scores.

### Step 6: Select a Target Job Role

The user can select a specific job role from the available 5 job roles.

### Step 7: View Skill Gap Analysis

The system compares the user's existing skills with the skills required for the selected job role.

It displays:

* Skills the user already has
* Skills that are missing

### Step 8: View Learning Roadmap

The application generates a learning roadmap based on the missing skills. This helps the user understand what they should learn to prepare for the selected job role.


## 8. Sample Output

For example, when a Data Analyst resume is uploaded, the application can detect skills such as:

* Python
* SQL
* Excel
* Pandas
* NumPy
* Matplotlib
* Power BI
* Data Analysis
* Statistics

The application then displays the following workflow:

Resume Text
     ↓
Detected Skills
     ↓
Job Match Scores
     ↓
Top 3 Recommended Jobs
     ↓
Skill Gap Analysis
     ↓
Learning Roadmap

The exact job match scores, missing skills, and learning roadmap may change depending on the uploaded resume and selected target job role.


## 9. Testing

The application was tested using different resumes and different test conditions.

### Test Cases

| Test Case | Description                      | Result |
| --------- | -------------------------------- | ------ |
| TC01      | PDF resume upload                | Pass   |
| TC02      | DOCX resume upload               | Pass   |
| TC03      | Skill detection                  | Pass   |
| TC04      | Different resume testing         | Pass   |
| TC05      | Job matching                     | Pass   |
| TC06      | Top 3 job recommendations        | Pass   |
| TC07      | Different target job roles       | Pass   |
| TC08      | Skill gap analysis               | Pass   |
| TC09      | Learning roadmap                 | Pass   |
| TC10      | Few-skill resume                 | Pass   |
| TC11      | Resume with no recognized skills | Pass   |
| TC12      | Fresh application launch         | Pass   |

The application successfully handled different resumes and produced different skill detection, job matching, skill-gap analysis, and learning-roadmap results.

Detailed test information is available in:

`tests/test_cases.csv`


## 10. Conclusion

The **AI Resume Analyzer and Job Recommendation System** provides a simple way to analyze resumes and understand suitable career opportunities.

The system extracts resume text, identifies skills, recommends suitable job roles, calculates job match scores, identifies missing skills, and generates a personalized learning roadmap.

The project demonstrates how Python, data processing, and a web-based Streamlit interface can be combined to create a useful resume analysis and career recommendation application.

This system can help students and job seekers understand their current skills and identify areas for improvement based on their desired career path.
