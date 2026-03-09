# AI Based Resume Screening System (ATS Simulator)

## 📌 Project Description

This project simulates an **Applicant Tracking System (ATS)** used by companies to screen resumes.
It analyzes a candidate's resume and compares it with a job description to calculate an **ATS match score**.

The system extracts text from a resume PDF, identifies relevant skills, and calculates similarity between the resume and job description.

---

## 🚀 Features

* Upload Resume in **PDF format**
* Paste **Job Description**
* Extract text from resume automatically
* Identify **important skills**
* Calculate **ATS similarity score**
* Simple **web interface using Streamlit**

---

## 🛠 Technologies Used

* Python
* Streamlit
* Natural Language Processing (NLP)
* Scikit-learn
* PDF text extraction

---

## 📂 Project Structure

ATS_PROJECT
│
├── app.py → Main Streamlit application
├── resume_parser.py → Extract text from resume PDF
├── similarity.py → Calculate similarity between resume and job description
├── skill_extractor.py → Extract skills from resume
├── requirements.txt → Required Python libraries

▶️ How to Run the Project

Install required libraries

pip install -r requirements.txt

Run the application

streamlit run app.py

Open the local URL in your browser.

📊 Use Case

This project helps:

Job seekers understand ATS scoring

Students learn resume screening techniques

Recruiters analyze resume-job matching

👩‍💻 Author

Rupanagudi Likhitha
