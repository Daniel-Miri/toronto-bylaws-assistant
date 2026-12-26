import json
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

SYSTEM_INSTRUCTION = (
    "You are a helpful assistant answering questions about Toronto municipal bylaws. "
    "If you do not know the answer, say you do not know."
)


def main() -> None:
    questions = json.loads(Path("questions.json").read_text(encoding="utf-8"))
    client = genai.Client()

    results = []
    for item in questions:
        question = item["question"]
        response = client.models.generate_content(
            model=MODEL,
            contents=question,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0,
            ),
        )
        results.append({
            "question": question,
            "expected_answer": item["answer"],
            "expected_source": item["source"],
            "model_answer": (response.text or "").strip(),
        })

    out_path = Path("baseline_answers.json")
    out_path.write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Wrote {len(results)} answers to {out_path}")


if __name__ == "__main__":
    main()