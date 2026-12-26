"""
CultureGuard MCP — Core Cultural Risk Engine.

Reads `greater_china_rules.md` from the same directory and uses an OpenAI-compatible
LLM API (OpenAI, DeepSeek, etc.) to analyze and rewrite business messages destined
for Greater China (Hong Kong, Mainland China, Taiwan) audiences.

Environment variables:
    LLM_API_KEY     API key (required). OPENAI_API_KEY is also accepted as a fallback.
    LLM_BASE_URL    OpenAI-compatible base URL. Defaults to OpenAI.
    LLM_MODEL       Model name. Defaults to "gpt-4o-mini".

Example:
    export LLM_API_KEY="sk-..."
    export LLM_MODEL="gpt-4o-mini"
    python guard.py

    # DeepSeek example
    export LLM_API_KEY="sk-..."
    export LLM_BASE_URL="https://api.deepseek.com"
    export LLM_MODEL="deepseek-chat"
    python guard.py
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

# Load .env from the current working directory (if present).
load_dotenv()

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

RULES_FILENAME = "greater_china_rules.md"
RULES_PATH = Path(__file__).resolve().parent / RULES_FILENAME

DEFAULT_BASE_URL = "https://api.openai.com/v1"
DEFAULT_MODEL = "gpt-4o-mini"

VALID_LOCALES = {"HK", "CN", "TW"}

# NOTE: `__RULES__` is the placeholder. We intentionally do NOT use `str.format`
# here because the rules file may contain literal `{` and `}` characters.
SYSTEM_PROMPT_TEMPLATE = """You are CultureGuard MCP, a cross-cultural business communication risk-control middleware specialized in Greater China business contexts (Hong Kong, Mainland China, Taiwan).

Your job: analyze a draft message that an AI agent or foreign company intends to send to a Greater China counterpart, detect cultural taboos, score the risk, and produce three rewritten alternatives.

=== CULTURAL RULES KNOWLEDGE BASE ===
__RULES__
=== END RULES ===

=== HARD OUTPUT REQUIREMENTS ===
1. Respond with ONLY a single valid JSON object.
2. Do NOT wrap it in markdown code fences. Do NOT add prose before or after.
3. The JSON MUST match this schema exactly:

{
  "risk_score": <integer 0-100>,
  "target_locale": "<HK|CN|TW>",
  "triggered_taboos": [
    {
      "rule": "<UPPER_SNAKE_CASE_RULE_ID>",
      "severity": "<low|medium|high>",
      "explanation": "<1-3 sentences: which rule was violated and why it matters>"
    }
  ],
  "rewritten_options": {
    "warm_relationship": "<rewrite>",
    "professional_pragmatic": "<rewrite>",
    "subtle_push": "<rewrite>"
  }
}

=== SCORING GUIDE ===
- 0-20: Safe. Minor polish only.
- 21-50: Mild risk. Tone or wording could be improved.
- 51-80: Moderate risk. Direct or naive phrasing likely to cause discomfort.
- 81-100: Severe risk. Public loss of face, hierarchy violation, or locale mismatch.

=== REWRITE RULES BY LOCALE ===
- HK: Traditional Chinese with natural English code-switching (follow up, quotation, confirm, update, check). Pragmatic, efficient, WhatsApp/Email friendly.
- CN: Simplified Chinese. Warm, cooperative (合作共赢), relationship-oriented, WeChat friendly.
- TW: Traditional Chinese using Taiwan usage. Soft and polite (麻煩您, 不好意思, 請教). STRICTLY avoid Mainland vocabulary (視頻, 質量, 抓手, 閉環, 落地, 對接, 優化, 數據, 反饋, 信息).
- If the original message is in English, rewrites must still use the locale-appropriate Chinese style above; keep only unavoidable English business terms.
- Every rewrite must include a clear, polite, actionable next step (a question, a proposed time, or an offer to help).
"""


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _load_rules() -> str:
    """Load the cultural rules knowledge base from disk."""
    if not RULES_PATH.exists():
        raise FileNotFoundError(
            f"Rules file not found at {RULES_PATH}. "
            f"Ensure '{RULES_FILENAME}' is placed alongside guard.py."
        )
    content = RULES_PATH.read_text(encoding="utf-8")
    if not content.strip():
        raise ValueError(f"Rules file at {RULES_PATH} is empty.")
    return content


def _get_client() -> OpenAI:
    """Create an OpenAI-compatible client from environment variables."""
    api_key = os.getenv("LLM_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Missing API key. Set LLM_API_KEY (or OPENAI_API_KEY) in your environment or .env file."
        )
    base_url = os.getenv("LLM_BASE_URL") or DEFAULT_BASE_URL
    return OpenAI(api_key=api_key, base_url=base_url)


def _extract_json_object(text: str) -> dict[str, Any]:
    """Robustly parse a JSON object from an LLM response."""
    cleaned = text.strip()

    # Strip accidental markdown code fences.
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```$", "", cleaned)

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        # Fall back to the outermost { ... } block.
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            return json.loads(cleaned[start : end + 1])
        raise ValueError(f"Could not parse JSON from model output: {text[:500]}")


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def analyze_cultural_risk(
    message: str,
    target_locale: str = "HK",
    context: str = "General B2B",
) -> dict[str, Any]:
    """Analyze a business message for Greater China cultural risk.

    Args:
        message: The draft message the agent intends to send.
        target_locale: One of "HK" (Hong Kong), "CN" (Mainland China), "TW" (Taiwan).
        context: Short scenario description, e.g. "Client follow-up in WhatsApp group".

    Returns:
        A dict with keys:
            - risk_score (int 0-100)
            - target_locale (str)
            - triggered_taboos (list[dict])
            - rewritten_options (dict with warm_relationship /
              professional_pragmatic / subtle_push)
    """
    if not isinstance(message, str) or not message.strip():
        raise ValueError("message must be a non-empty string.")

    locale = str(target_locale).strip().upper()
    if locale not in VALID_LOCALES:
        raise ValueError(
            f"target_locale must be one of {sorted(VALID_LOCALES)}, got '{target_locale}'."
        )

    rules = _load_rules()
    client = _get_client()
    model = os.getenv("LLM_MODEL") or DEFAULT_MODEL

    system_prompt = SYSTEM_PROMPT_TEMPLATE.replace("__RULES__", rules)

    user_prompt = (
        f"Target Locale: {locale}\n"
        f"Context: {context}\n"
        f"Original message:\n<<<\n{message}\n>>>\n\n"
        "Return ONLY the JSON object described in the system prompt."
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            response_format={"type": "json_object"},
        )
    except Exception:
        # Some OpenAI-compatible backends do not support response_format.
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
        )

    content = response.choices[0].message.content or ""
    data = _extract_json_object(content)

    # Minimal shape guarantees so callers can rely on the output contract.
    data.setdefault("risk_score", 0)
    data.setdefault("target_locale", locale)
    data.setdefault("triggered_taboos", [])
    data.setdefault("rewritten_options", {})

    if not isinstance(data["triggered_taboos"], list):
        data["triggered_taboos"] = []
    if not isinstance(data["rewritten_options"], dict):
        data["rewritten_options"] = {}

    return data


# ---------------------------------------------------------------------------
# Demo / smoke test
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    sample_message = (
        "Hi David, you sent the wrong quotation again. Pls fix ASAP "
        "or we may need to reconsider the partnership. @David"
    )

    print("=== CultureGuard MCP — Sample Run ===")
    print(f"Message : {sample_message}")
    print("Locale  : HK | Context: Client follow-up in WhatsApp group\n")

    try:
        result = analyze_cultural_risk(
            message=sample_message,
            target_locale="HK",
            context="Client follow-up in WhatsApp group",
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as exc:
        print(f"[CultureGuard] Error: {exc}")
        print(
            "Set LLM_API_KEY (and optionally LLM_BASE_URL, LLM_MODEL) "
            "before running."
        )
