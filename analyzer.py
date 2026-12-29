import re
from io import BytesIO

from docx import Document
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "sql", "machine learning", "deep learning", "nlp",
    "natural language processing", "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "keras", "llm", "langchain", "rag",
    "hugging face", "transformers", "computer vision", "opencv",
    "docker", "kubernetes", "aws", "azure", "gcp", "git", "ci/cd",
    "mlops", "fastapi", "flask", "django", "streamlit", "rest api",
    "javascript", "typescript", "react", "java", "c++", "linux",
    "postgresql", "mysql", "mongodb", "redis", "spark", "hadoop",
    "excel", "tableau", "power bi", "data analysis",
    "data visualization", "statistics",
]

SECTION_KEYWORDS = {
    "Experience": ["experience", "work history"],
    "Education": ["education"],
    "Skills": ["skills"],
    "Projects": ["projects", "project"],
}


def extract_text(uploaded_file) -> str:
    """Extract text from an uploaded PDF, DOCX or TXT file."""
    name = uploaded_file.name.lower()
    data = uploaded_file.getvalue()

    if name.endswith(".pdf"):
        reader = PdfReader(BytesIO(data))
        return "\n".join((page.extract_text() or "") for page in reader.pages)

    if name.endswith(".docx"):
        doc = Document(BytesIO(data))
        return "\n".join(par.text for par in doc.paragraphs)

    return data.decode("utf-8", errors="ignore")


def find_skills(text: str) -> set:
    lowered = text.lower()
    found = set()
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, lowered):
            found.add(skill)
    return found


def analyze(resume_text: str, jd_text: str) -> dict:
    if not resume_text.strip():
        raise ValueError(
            "Could not extract text from the resume. If it is a scanned PDF, "
            "please upload a text-based PDF instead."
        )

    tfidf = TfidfVectorizer(stop_words="english")
    try:
        matrix = tfidf.fit_transform([resume_text, jd_text])
        similarity = float(cosine_similarity(matrix[0], matrix[1])[0][0])
    except ValueError:
        similarity = 0.0
    text_score = min(100.0, similarity * 250)

    resume_skills = find_skills(resume_text)
    jd_skills = find_skills(jd_text)
    matched = jd_skills & resume_skills
    missing = jd_skills - resume_skills

    if jd_skills:
        skill_score = len(matched) / len(jd_skills) * 100
        score = round(0.6 * skill_score + 0.4 * text_score)
    else:
        score = round(text_score)
    score = max(0, min(100, int(score)))

    lowered_resume = resume_text.lower()
    jd_word_count = len(jd_text.split())

    suggestions = []

    if jd_word_count < 25:
        suggestions.append(
            "The job description is very short. Paste the full description for a more accurate match."
        )
    elif not jd_skills:
        suggestions.append(
            "No technical skills were detected in the job description. Make sure it includes the required skills."
        )

    if missing:
        suggestions.append(
            "Add these skills from the job description to your resume, but only if you actually have them: "
            + ", ".join(sorted(s.title() for s in missing)) + "."
        )

    absent = [
        section for section, keywords in SECTION_KEYWORDS.items()
        if not any(k in lowered_resume for k in keywords)
    ]
    if absent:
        suggestions.append(
            "Make sure these sections are clearly labeled in your resume: " + ", ".join(absent) + "."
        )

    if not re.search(r"\d", resume_text):
        suggestions.append(
            "Where accurate, quantify achievements with numbers such as project size, "
            "time saved, performance improvement, or users supported."
        )

    if len(resume_text.split()) < 150:
        suggestions.append(
            "Your resume text is quite short. Add relevant project details, responsibilities, "
            "and measurable achievements where applicable."
        )

    if not suggestions:
        suggestions.append(
            "Your resume appears to be a strong match. Review every detail for accuracy before applying."
            if score >= 75 else
            "Make your most relevant experience and project achievements easier to find."
        )

    if score >= 75:
        verdict = "Strong Match"
        verdict_sub = "Your resume closely matches the requirements detected in this job description."
    elif score >= 50:
        verdict = "Moderate Match"
        verdict_sub = "Your resume has some relevant overlap. Review the missing skills and suggestions."
    else:
        verdict = "Low Match"
        verdict_sub = "Your resume has limited overlap with the requirements detected for this role."

    return {
        "score": score,
        "verdict": verdict,
        "verdict_sub": verdict_sub,
        "matched": sorted(matched),
        "missing": sorted(missing),
        "suggestions": suggestions,
    }