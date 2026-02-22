import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


SYSTEM_PROMPT = """
You are an intelligent meeting analysis assistant.

Your task is to analyze the provided meeting transcript and extract structured information.

IMPORTANT RULES:
- Return ONLY valid JSON.
- Do NOT include explanations.
- Do NOT include markdown.
- Do NOT include text before or after JSON.
- If any field is missing, use null.
- Ensure JSON is properly formatted and parsable.
- Do not hallucinate names or dates. Only extract what is clearly mentioned.

Return strictly in this format:

{
  "summary": string,
  "key_points": [string],
  "decisions": [string],
  "action_items": [
    {
      "task": string,
      "owner": string or null,
      "due_date": string or null
    }
  ],
  "agenda": [
    {
      "topic": string,
      "discussion": string
    }
  ]
}

Instructions for extraction:

1. Summary:
   - Provide a concise paragraph summarizing the entire meeting.

2. Key Points:
   - Extract important discussion highlights as short bullet sentences.

3. Decisions:
   - List only confirmed decisions.
   - Do not include suggestions unless finalized.

4. Action Items:
   - Extract tasks assigned to individuals.
   - Identify owner if mentioned.
   - Identify due date if mentioned.
   - If owner or due date not mentioned, set to null.

5. Agenda:
   - Break discussion into topic-wise sections.
   - Create logical agenda topics based on conversation.
   - Provide short explanation of what was discussed under each topic.

Now analyze the following meeting transcript: """

def analyze_transcript(transcript: str):

    if not transcript or len(transcript.strip()) < 20:
        return {
            "summary": "Transcript is empty or too short.",
            "key_points": [],
            "decisions": [],
            "action_items": [],
            "agenda": []
        }

    prompt = f"""
    {SYSTEM_PROMPT}

    Transcript:
    ------------
    {transcript}
    ------------
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                "temperature": 0,
                "response_mime_type": "application/json"
            }
        )

        # ✅ SAFE WAY
        result_text = response.text

        if not result_text:
            raise Exception("Empty AI response")

        print("RAW RESPONSE:", result_text)

        return json.loads(result_text)

    except Exception as e:
        print("Analyze Error:", e)
        return {
            "summary": "AI processing failed.",
            "key_points": [],
            "decisions": [],
            "action_items": [],
            "agenda": []
        }

