# 📧 AI Cold Email Generator

An AI-powered application that automatically generates personalized cold emails for job opportunities by extracting job details from websites and matching them with relevant portfolio projects.

Built using **LangChain, Groq LLMs, FAISS Vector Search, Sentence Transformers, and Streamlit**.

---

# 🚀 Features

- 🌐 Scrape job postings directly from a career page URL
- 🧠 Extract structured job information using LLMs
- 🔎 Match job skills with portfolio projects using **FAISS vector search**
- ✉️ Generate personalized cold emails automatically
- ⚡ Fast inference powered by **Groq LLMs**
- 🖥️ Interactive UI built with **Streamlit**

---

# 🏗️ System Architecture

1. User inputs a **job posting URL**
2. The webpage content is **scraped**
3. Text is **cleaned and processed**
4. LLM extracts structured job data:
   - Role
   - Experience
   - Skills
   - Description
5. Skills are matched with portfolio projects using **FAISS similarity search**
6. The LLM generates a **personalized cold email**

---

# 📂 Project Structure
cold-email-generator
│
├── main.py # Streamlit application
├── chains.py # LLM chains (job extraction + email generation)
├── portfolio.py # Portfolio vector search (FAISS)
├── utils.py # Text cleaning utilities
│
├── resource
│ └── portfolio_dataset.csv
│
├── .env # API keys (not pushed to GitHub)
├── requirements.txt
└── README.md


---

# ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/cold-email-generator.git
cd cold-email-generator
2️⃣ Create a virtual environment
python -m venv .venv

Activate it:

Windows

.venv\Scripts\activate

Mac/Linux

source .venv/bin/activate
3️⃣ Install dependencies
pip install -r requirements.txt
🔑 Environment Variables

Create a .env file in the root directory.

GROQ_API_KEY=your_groq_api_key_here

You can get your API key from:

https://console.groq.com

▶️ Run the Application
streamlit run main.py

The app will open in your browser:

http://localhost:8501
📊 Example Workflow

Input:

https://jobs.company.com/software-engineer

Output: Subject: Helping Build Scalable AI Solutions

Hi [Hiring Manager],

I came across your opening for a Software Engineer and was excited to see your focus on scalable backend systems...

Here are some relevant projects:
- https://example.com/react-portfolio
- https://example.com/full-stack-js-portfolio

Looking forward to discussing how AtliQ can support your engineering goals.

Best,
Mohan
Business Development Executive
AtliQ

🧠 Tech Stack
Technology	Purpose
Python	Core programming language
Streamlit	Web application UI
LangChain	LLM orchestration
Groq LLM	Fast inference for AI tasks
Sentence Transformers	Text embeddings
FAISS	Vector similarity search
Pandas	Dataset handling