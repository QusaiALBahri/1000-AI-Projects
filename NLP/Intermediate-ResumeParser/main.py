import spacy
from spacy.matcher import Matcher
import pdfplumber
import json

class ResumeParser:
    def __init__(self):
        # Load the English medium model for better NER accuracy
        try:
            self.nlp = spacy.load("en_core_web_md")
        except OSError:
            print("Downloading spacy model...")
            from spacy.cli import download
            download("en_core_web_md")
            self.nlp = spacy.load("en_core_web_md")

    def extract_text_from_pdf(self, pdf_path):
        """Extracts raw text from a PDF file."""
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"
        return text

    def parse_resume(self, text):
        """
        Uses Spacy NER and rule-based matching to extract 
        key entities from the resume text.
        """
        doc = self.nlp(text)
        resume_data = {
            "name": None,
            "email": None,
            "phone": None,
            "skills": [],
            "experience": []
        }

        # 1. Extract Name (Usually the first PERSON entity)
        for ent in doc.ents:
            if ent.label_ == "PERSON" and not resume_data["name"]:
                resume_data["name"] = ent.text

        # 2. Extract Email and Phone using Spacy's built-in patterns
        for ent in doc.ents:
            if ent.label_ == "EMAIL": # Custom or rule-based
                resume_data["email"] = ent.text

        # 3. Extract Skills using a Matcher (Intermediate Concept)
        skill_keywords = ["Python", "Java", "React", "TensorFlow", "PyTorch", "SQL", "AWS", "Docker"]
        matcher = Matcher(self.nlp.vocab)
        patterns = [[{"LOWER": skill.lower()}] for skill in skill_keywords]
        matcher.add("SKILLS", patterns)
        
        matches = matcher(doc)
        for match_id, start, end in matches:
            span = doc[start:end]
            resume_data["skills"].append(span.text)
        
        resume_data["skills"] = list(set(resume_data["skills"]))
        return resume_data

if __name__ == "__main__":
    parser = ResumeParser()
    try:
        raw_text = parser.extract_text_from_pdf("resume.pdf")
        parsed_info = parser.parse_resume(raw_text)
        print(json.dumps(parsed_info, indent=4))
    except FileNotFoundError:
        print("Please provide a valid 'resume.pdf' file.")
