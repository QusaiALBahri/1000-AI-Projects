import os
import datetime
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from openai import OpenAI

os.environ["OPENAI_API_KEY"] = "your-openai-key"
client = OpenAI()

class AICalendarManager:
    def __init__(self):
        self.service = self._authenticate_google()

    def _authenticate_google(self):
        creds = Credentials.from_authorized_user_file('token.json', ['https://www.googleapis.com/auth/calendar'])
        return build('calendar', 'v3', credentials=creds)

    def get_upcoming_events(self):
        now = datetime.datetime.utcnow().isoformat() + 'Z'
        events_result = self.service.events().list(calendarId='primary', timeMin=now,
                                              maxResults=10, singleEvents=True,
                                              orderBy='startTime').execute()
        return events_result.get('items', [])

    def schedule_event(self, summary, start_time, end_time):
        event = {
            'summary': summary,
            'start': {'dateTime': start_time, 'timeZone': 'UTC'},
            'end': {'dateTime': end_time, 'timeZone': 'UTC'},
        }
        event = self.service.events().insert(calendarId='primary', body=event).execute()
        return event.get('htmlLink')

    def process_request(self, user_text):
        prompt = (
            f"Extract the event details from this text: '{user_text}'. "
            "Return ONLY a JSON object with keys: 'action' (either 'view' or 'create'), "
            "'summary', 'start_time' (ISO format), and 'end_time' (ISO format). "
            "If the user wants to view events, set action to 'view'."
        )
        
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "system", "content": "You are a scheduling assistant."},
                      {"role": "user", "content": prompt}]
        )
        
        import json
        return json.loads(response.choices[0].message.content)

if __name__ == "__main__":
    manager = AICalendarManager()
    user_input = input("How can I help with your calendar? ")
    
    try:
        cmd = manager.process_request(user_input)
        if cmd['action'] == 'view':
            events = manager.get_upcoming_events()
            print(f"Your next events: {events}")
        elif cmd['action'] == 'create':
            link = manager.schedule_event(cmd['summary'], cmd['start_time'], cmd['end_time'])
            print(f"Event created! Link: {link}")
    except Exception as e:
        print(f"Error: {e}")
