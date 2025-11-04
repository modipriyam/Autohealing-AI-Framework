# ai/ai_locator_finder.py
from openai import OpenAI
from config.ai_settings import MODEL_NAME, OPENAI_API_KEY
import re

client = OpenAI(api_key=OPENAI_API_KEY)

# Ignore if we get generic tag
INVALID_SELECTORS = ["html", "body", "div"]

# Regex to match valid CSS / Playwright selectors
SELECTOR_REGEX = re.compile(r'^[#.\w\[\]:\(\)"\'\s>=-]+$')

def clean_ai_selector(raw: str) -> str:
    # Remove markdown code block markers like ```css or ```
    raw = re.sub(r'^```[\w]*|```$', '', raw, flags=re.MULTILINE).strip()

    # Split by lines and clean each
    for line in raw.splitlines():
        line = line.strip().strip('`"\'')
        if not line:
            continue
        if line.lower() in INVALID_SELECTORS:
            continue
        if SELECTOR_REGEX.fullmatch(line):
            return line

    raise ValueError(f"AI returned invalid selector: {raw}")


def ask_ai_for_selector(dom: str, failed_selector: str, purpose: str, retries: int = 3) -> str:

    prompt = f"""
                You are an expert QA automation engineer. A Playwright locator failed for an element on a web page.
                Failed selector: {failed_selector}
                Purpose: {purpose}
                DOM snapshot (first 15000 chars):
                {dom}
                Return ONLY a valid Playwright selector that will uniquely select this element.
                - Prefer: role selectors (e.g., role="button"), text selectors (e.g., :has-text("Login")), or CSS selectors with ids/classes.
                - DO NOT return generic tags like 'html', 'body', or 'div'.
                - DO NOT include explanations or extra text.
                - ONLY return the selector itself.
            """

    last_output = None
    for attempt in range(retries):
        resp = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )
        raw_selector = resp.choices[0].message.content.strip()
        last_output = raw_selector

        try:
            ai_selector = clean_ai_selector(raw_selector)
            print(f"[AI-Heal] Raw AI output:\n{raw_selector}")
            print(f"[AI-Heal] Cleaned selector:\n{ai_selector}")
            return ai_selector
        except ValueError:
            print(f"[AI-Heal] Invalid AI selector returned, retrying... ({attempt+1}/{retries})")
            continue

    raise Exception(f"AI failed to provide a valid selector. Last output: {last_output}")
