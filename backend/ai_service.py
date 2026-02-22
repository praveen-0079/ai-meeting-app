import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
# models = client.models.list()

# for m in models:
#     print(m.name)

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

# def transcribe_audio(file_path: str):
#     try:
#         with open(file_path, "rb") as audio_file:
#             response = client.models.generate_content(
#                 model="gemini-2.5-flash",
#                 contents=[
#                     {
#                         "role": "user",
#                         "parts": [
#                             {"text": "Transcribe this meeting audio into clean readable text."},
#                             {
#                                 "inline_data": {
#                                     "mime_type": "audio/mp3",
#                                     "data": audio_file.read()
#                                 }
#                             }
#                         ]
#                     }
#                 ],
#                 config={
#                     "temperature": 0
#                 }
#             )

#         return response.text

#     except Exception as e:
#         print("Transcription Error:", e)
#         return None
    # ai_text = response.text.strip()

    # print("RAW GEMINI OUTPUT:")
    # print(ai_text)

    # # Remove markdown if present
    # if ai_text.startswith("```"):
    #     ai_text = ai_text.replace("```json", "").replace("```", "").strip()

    # try:
    #     return json.loads(ai_text)
    # except json.JSONDecodeError as e:
    #     print("JSON ERROR:", e)
    #     return {
    #         "summary": "AI returned invalid JSON",
    #         "raw_output": ai_text
    #     }


# def analyze_transcript(transcript: str):
#     response = client.models.generate_content(
#         model="gemini-2.5-flash",
#         contents=SYSTEM_PROMPT + "\n\nTranscript:\n" + transcript,
#         config={
#             "temperature": 0,
#             "response_mime_type": "application/json"
#         }
#     )

#     # 🔥 Extract text
#     ai_text = response.text

#     # Convert string → JSON
#     try:
#         ai_json = json.loads(ai_text.)
#     except json.JSONDecodeError:
#         print("Invalid JSON from Gemini")
#         print(ai_text)
#         return None

#     return response.text

# def analyze_transcript(transcript: str):
    # models = client.models.list()
    # for m in models:
    #         print(m.name)
    # response = client.models.generate_content(
    #     model="gemini-2.5-flash",
    #     contents=SYSTEM_PROMPT + "\n\nTranscript:\n" + transcript,
    #     config={
    #         "temperature": 0,
    #         "response_mime_type": "application/json"
    #     }
    # )
    # models = client.models.list()
        # for m in client.models:
        #     print(m.name)
    # print(response.text)

    # return json.loads(response.text)
# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# SYSTEM_PROMPT = """
# You are a meeting analysis assistant.
# Return ONLY valid JSON.
# """

# model = genai.GenerativeModel(
#     "gemini-1.5-flash",
#     generation_config={
#         "temperature": 0,
#         "response_mime_type": "application/json"
#     }
# )

# def analyze_transcript(transcript: str):
#     response = model.generate_content(
#         SYSTEM_PROMPT + "\n\nTranscript:\n" + transcript
#     )

#     return json.loads(response.text)
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def generate_summary(transcript: str):
#     prompt = f"""
# Return structured JSON only in this format:

# {{
#   "summary": "",
#   "key_points": [],
#   "decisions": [],
#   "action_items": [
#       {{
#          "task": "",
#          "owner": "",
#          "due_date": ""
#       }}
#   ],
#   "agenda": [
#       {{
#          "topic": "",
#          "discussion": ""
#       }}
#   ]
# }}

# Transcript:
# {transcript}
# """

#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[{"role": "user", "content": prompt}],
#         temperature=0.3,
#     )

#     return json.loads(response.choices[0].message.content)


# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# SYSTEM_PROMPT = """
# You are a meeting analysis assistant.

# Extract structured information from the meeting transcript.

# Return ONLY valid JSON in this exact format:

# {
#   "summary": string,
#   "key_points": [string],
#   "decisions": [string],
#   "action_items": [
#     {
#       "task": string,
#       "owner": string or null,
#       "due_date": string or null
#     }
#   ],
#   "agenda": [
#     {
#       "topic": string,
#       "discussion": string
#     }
#   ]
# }

# Do not include explanations.
# Return only valid JSON.
# """

# model = genai.GenerativeModel(
#     model_name="gemini-1.5-flash-latest",
#     generation_config={
#         "temperature": 0,
#         "response_mime_type": "application/json"
#     }
# )


# def analyze_transcript(transcript: str):
#     response = model.generate_content(
#         SYSTEM_PROMPT + "\n\nTranscript:\n" + transcript,
#         