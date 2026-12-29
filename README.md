# AI Resume Analyzer & Job Matcher

Upload your resume (PDF, DOCX or TXT), paste a job description, and get an instant analysis. The app extracts the requirements from the job description, checks them against your resume, and shows a match score, matched and missing skills, an experience check, and practical suggestions to improve your resume.

**Live Demo:** _add your Streamlit Community Cloud link here_

## Features

- **Match Score:** A weighted score based on requirement coverage and text similarity.
- **Requirement Extraction:** Pulls tools, skills and phrases directly from the job description, so it works for any role (frontend, data, backend, design and more), not just a fixed list.
- **Synonym Matching:** Recognizes common aliases such as `JS` for JavaScript and `k8s` for Kubernetes.
- **Experience Check:** Compares the years of experience asked for in the job description with the experience found in your resume, using explicit mentions and date ranges.
- **Resume Checks:** Looks for key sections, contact details (email and phone), quantified achievements and resume length.
- **Clear Feedback:** Shows matched skills, missing skills and point-wise suggestions.
- **Multiple Formats:** Supports PDF, DOCX and TXT resumes.
- **Responsive UI:** Works on phones, tablets, laptops and large screens.

## Tech Stack

- **Python 3.12**
- **Streamlit** for the web interface
- **scikit-learn** (TF-IDF and cosine similarity)
- **pypdf** and **python-docx** for reading resumes
- **Bootstrap 5** and custom CSS for responsive layout

## Project Structure

```
resume-analyzer/
├── app.py                 # Streamlit UI and layout
├── analyzer.py            # Resume parsing, requirement extraction and scoring
├── requirements.txt       # Python dependencies
├── .streamlit/
│   └── config.toml        # Theme configuration
└── README.md
```

## Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/resume-analyzer.git
   cd resume-analyzer
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

5. Open http://localhost:8501 in your browser.

## Deploy on Streamlit Community Cloud

1. Push the project to a public GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**, select your repository, and set the main file path to `app.py`.
4. Click **Deploy**. Streamlit installs the packages from `requirements.txt` automatically.

## How the Score Works

- **75%** comes from how many job requirements are found in the resume.
- **25%** comes from TF-IDF text similarity between the resume and the job description.

## Limitations

- Keyword and rule based matching, not a language model, so results depend on the wording used in the job description and resume.
- Experience is estimated from years mentioned and date ranges, so it is an approximation.
- Grammar and spelling are not checked.
- Scanned PDFs (images without selectable text) cannot be read.

## License

This project is open source. Add your preferred license here.