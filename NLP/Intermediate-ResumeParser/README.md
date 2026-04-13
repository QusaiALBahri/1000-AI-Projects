# ResumeParser (Intermediate)

## Overview
An AI-powered resume parser that extracts key information (Name, Email, Skills) from PDF documents using Natural Language Processing (NLP).

## Tech Stack
- **Language:** Python 3.x
- **NLP Library:** Spacy (NER & Matcher)
- **PDF Processing:** pdfplumber

## Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Download the Spacy model:
   ```bash
   python -m spacy download en_core_web_md
   ```

## Usage
1. Place your resume in the root directory as `resume.pdf`.
2. Run the script:
   ```bash
   python main.py
   ```

## AI Tutorial: Named Entity Recognition (NER)
### What is NER?
Named Entity Recognition is a subtask of NLP that seeks to locate and classify named entities mentioned in unstructured text into predefined categories (e.g., Person, Organization, Location).

### How it works in this project:
1. **Statistical Models:** We use `en_core_web_md`, a pre-trained model that has "seen" millions of words and understands the context of a word (e.g., if a word follows "Mr.", it is likely a `PERSON`).
2. **Rule-Based Matching:** Since technical skills (like "Docker" or "React") are often too specific for general NER models, we implement a `Matcher`. This allows us to define exact tokens to look for, combining the power of statistical AI with deterministic rules.
3. **Pipeline:** Text $\rightarrow$ Tokenization $\rightarrow$ POS Tagging $\rightarrow$ NER $\rightarrow$ Structured JSON.
