import json

MOCK_API_RESPONSE = """
{
  "model": "gemini-2.5-flash",
  "summary": "Sprint sync confirmed API schema and moved QA kickoff to next week.",
  "action_items": [
    "Finalize JSON output keys",
    "Add unit tests for parser"
  ],
  "usage": {
    "input_tokens": 120,
    "output_tokens": 46
  }
}
"""


def parse_summary_response(raw_json: str) -> dict:
  data = json.loads(raw_json)
  if not isinstance(data, dict):
    raise ValueError("Expected JSON object at root")

  for key in ("summary", "action_items"):
    if key not in data:
      raise ValueError(f"Missing required key: {key}")

  return data


def main() -> None:
  parsed = parse_summary_response(MOCK_API_RESPONSE)
  usage = parsed.get("usage", {})

  print("Summary:", parsed["summary"])
  print("Action Items:")
  for item in parsed["action_items"]:
    print(f"  - {item}")
  print(
      f"Tokens used: in={usage.get('input_tokens', 0)},"
      f" out={usage.get('output_tokens', 0)}"
  )


if __name__ == "__main__":
  main()