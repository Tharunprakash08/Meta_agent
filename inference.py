import os
import requests
import json
from dotenv import load_dotenv
import google.generativeai as genai

# =========================
# LOAD ENV
# =========================
load_dotenv()

API_BASE = os.getenv("API_BASE_URL", "http://127.0.0.1:7860")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

print("KEY:", GEMINI_KEY)
# =========================
# INIT GEMINI
# =========================
use_gemini = False

if GEMINI_KEY:
    try:
        genai.configure(api_key=GEMINI_KEY)
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        use_gemini = True
    except Exception as e:
        print(f"[ERROR] Gemini init failed: {e}")

# =========================
# FALLBACK POLICY (FREE)
# =========================
def fallback_policy(state):
    deliveries = [d for d in state["deliveries"] if not d["completed"]]

    if not deliveries:
        return {"next_stop_id": 0}

    # Sort by priority DESC, deadline ASC
    deliveries.sort(key=lambda d: (-d["priority"], d["deadline"]))

    return {"next_stop_id": deliveries[0]["id"]}


# =========================
# GEMINI CALL
# =========================
def call_llm(state):

    if not use_gemini:
        print("[INFO] Using fallback policy (no Gemini key)")
        return fallback_policy(state)

    prompt = f"""
You are a delivery optimization AI.

Goal:
Maximize reward by selecting next_stop_id.

Consider:
- Priority (higher first)
- Deadlines (urgent first)
- Distance (shortest path)
- Traffic & weather impact

Current State:
{json.dumps(state)}

Return ONLY JSON:
{{
  "next_stop_id": <int>
}}
"""

    try:
        response = model.generate_content(prompt)
        content = response.text.strip()

        # Clean JSON formatting
        if content.startswith("```"):
            content = content.replace("```json", "").replace("```", "").strip()

        return json.loads(content)

    except Exception as e:
        print(f"[ERROR] Gemini failed: {e}")
        return fallback_policy(state)


# =========================
# MAIN LOOP
# =========================
def run():
    print("[START] Running inference")
    print("API_BASE =", API_BASE)

    try:
        response = requests.post(
            f"{API_BASE}/reset",
            json={"task": "hard"}
        )

        if response.status_code != 200:
            raise Exception("Reset API failed")

        state = response.json()["state"]

    except Exception as e:
        print(f"[ERROR] Reset failed: {e}")
        return

    done = False
    step_count = 0

    while not done and step_count < 50:
        try:
            action = call_llm(state)

            response = requests.post(
                f"{API_BASE}/step",
                json={"action": action}
            )

            if response.status_code != 200:
                raise Exception("Step API failed")

            step_res = response.json()

            print(f"[STEP] {json.dumps(step_res)}")

            state = step_res["state"]
            done = step_res["done"]
            step_count += 1

        except Exception as e:
            print(f"[ERROR] Step failed: {e}")
            break

    print("[END] Completed")


# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    run()