import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


def parse_summary_response(raw_json: str) -> dict:
  """Unpacks JSON text and checks that required keys are present."""
  try:
    data = json.loads(raw_json)
  except json.JSONDecodeError as e:
    raise ValueError(f"AI did not return valid JSON: {e}")

  if not isinstance(data, dict):
    raise ValueError("Expected a JSON object (dictionary) at the top level.")

  for key in ("summary", "action_items"):
    if key not in data:
      raise ValueError(f"Missing required key: {key}")

  return data


def main() -> None:
  # 1. Load your secret API key from .env
  load_dotenv()
  api_key = os.getenv("GEMINI_API_KEY")
  if not api_key:
    raise RuntimeError("Missing GEMINI_API_KEY in your .env file.")

  # 2. Connect to Gemini
  client = genai.Client(api_key=api_key)

  sample_notes = (
      "Sprint sync: API schema is finalized. QA testing moves to next week. "
      "Sania will add unit tests for the JSON parser and update README."
  )

  # 3. Ask Gemini to reply strictly in JSON
  prompt = f"""
    Summarize the meeting notes below.
    Return ONLY a JSON object with these exact keys:
    - "summary": a 1-sentence summary string
    - "action_items": a list of short task strings

    Notes:
    {sample_notes}
    """

  response = client.models.generate_content(
model="gemini-3.5-flash-lite",
      contents=prompt,
      config=types.GenerateContentConfig(
          response_mime_type="application/json"
      ),
  )

  # 4. Validate the real reply before using it
  parsed = parse_summary_response(response.text)

  print("Summary:", parsed["summary"])
  print("Action Items:")
  for item in parsed["action_items"]:
    print(f"  - {item}")


if __name__ == "__main__":
  main()