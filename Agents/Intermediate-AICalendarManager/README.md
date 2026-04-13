# AICalendarManager (Intermediate)

## Overview
An AI agent that converts natural language requests into actual Google Calendar events.

## Tech Stack
- **LLM:** GPT-4 (for Intent Parsing)
- **API:** Google Calendar API v3
- **Language:** Python

## Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. **Google Cloud Setup:**
   - Enable "Google Calendar API" in Google Cloud Console.
   - Download `credentials.json` and generate `token.json`.

## Usage
1. Run the script:
   ```bash
   python main.py
   ```
2. Type: "Schedule a gym session for tomorrow from 8am to 9am".

## AI Tutorial: Function Calling & Intent Parsing
### Intent Parsing
The core of this agent is **Intent Parsing**. We use an LLM as a "translator" that converts unstructured human speech into a structured JSON format.

### The Agent Loop:
1. **Input:** "I need a meeting with Sarah on Friday at 10am."
2. **LLM Processing:** The LLM identifies the `action` (create), the `summary`, and calculates the `ISO timestamp`.
3. **API Execution:** The Python script makes a REST call to the Google Calendar API.
