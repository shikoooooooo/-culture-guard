# CultureGuard MCP

> Cross-cultural risk-control middleware for AI agents operating in Greater China
> business contexts — Hong Kong (HK), Mainland China (CN), and Taiwan (TW).

**CultureGuard MCP** is a plug-and-play MCP server that intercepts AI-generated
business messages **before** they are sent to a Greater China counterpart. It
detects cultural landmines (public loss of face, hierarchy violations, locale
terminology mismatches, threatening language) and rewrites them into authentic,
high-EQ, locale-correct messages.

Built for engineers building customer-facing AI agents, and for multinational
teams whose AI tools routinely embarrass them in WeChat / WhatsApp / LINE threads.

---

## 💥 The Problem — A Real-World Failure

Ask a naive LLM to chase a client in a WeChat group and watch it torch the
relationship. Here's an actual contrast:

| | Message | Risk score | Outcome |
|---|---|---|---|
| **Raw ChatGPT** (no guard) | `Hi David, you sent the wrong quotation again. Pls fix ASAP or we may need to reconsider the partnership. @David` | **92 / 100** 🔴 | Public loss of face, first-name overreach to a director, "reconsider partnership" reads as an existential threat. Relationship damaged. |
| **CultureGuard** (HK rewrite) | `Hi David，唔好意思要再跟進一下 🙏 今次份 quotation 有幾個位同之前嘅 version 有啲出入，想同你 confirm 下睇下係咪我哋理解上有誤會。你方便嘅時候可以喺群組度 update 一下，如果有咩需要我哋配合隨時話我知，大家一齊搞掂佢。Thanks！` | **6 / 100** 🟢 | Preserves face, offers a shared-fault explanation, keeps a clear action, sounds like a real Hong Kong account manager. |

**Same intent. Same recipient. Two completely different outcomes.**
That's what CultureGuard is for.

---

## ✨ What It Does

- **Scores cultural risk** on a 0–100 scale with a calibrated rubric.
- **Detects specific taboos** (returned as rule IDs, not vague "tone issues"):
  - `MIANZI_PUBLIC_CALLOUT` — public `@`-ing a client about an error
  - `MIANZI_DIRECT_NO` — direct "No" / "Impossible" to a client
  - `MIANZI_THREAT_ESCALATION` — threatening to "reconsider the partnership"
  - `HIERARCHY_FIRST_NAME_OVERREACH` — calling a director by their first name
  - `HIERARCHY_DIRECT_IMPERATIVE` — bare imperatives to a superior
  - `SUBTEXT_POLITE_DECLINE` — pushing after a "我哋研究下 / 有啲難度" soft-no
  - `REGISTER_EMOJI_OVERLOAD` — more than 2 emojis in a professional message
  - `LOCALE_TW_MAINLAND_TERM` — Mainland vocabulary (視頻, 質量, 抓手…) in a Taiwan thread
- **Rewrites into 3 safe alternatives** in the recipient's authentic local style:
  - `warm_relationship` — softest, relationship-preserving
  - `professional_pragmatic` — businesslike and clear
  - `subtle_push` — politely firm, for chasing and deadlines
- **Strict tri-regional segregation**: HK (Traditional Chinese + natural English
  code-switching), CN (Simplified Chinese, warm/cooperative), TW (Traditional
  Chinese Taiwan usage, soft polite tone, Mainland terms forbidden).
- **Runs entirely on your own API key** — compatible with OpenAI and DeepSeek.

---

## 🚀 Installation — 3 Steps

### Step 1 — Clone and install

```bash
git clone https://github.com
cd -culture-guard
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2 — Configure your API key

CultureGuard works with OpenAI, DeepSeek, or any OpenAI-compatible provider:

```bash
# Option A: OpenAI
export LLM_API_KEY="sk-your-openai-key"
export LLM_MODEL="gpt-4o-mini"

# Option B: DeepSeek (Recommended for cost-efficiency & Chinese nuance)
export LLM_API_KEY="sk-your-deepseek-key"
export LLM_BASE_URL="https://deepseek.com"
export LLM_MODEL="deepseek-chat"
```

### Step 3 — Connect to Claude Desktop or Cursor

Add CultureGuard to your `claude_desktop_config.json` (or Cursor MCP settings):

```json
{
  "mcpServers": {
    "culture-guard": {
      "command": "python",
      "args": ["/absolute/path/to/-culture-guard/mcp_server.py"],
      "env": {
        "LLM_API_KEY": "sk-your-api-key",
        "LLM_BASE_URL": "https://deepseek.com",
        "LLM_MODEL": "deepseek-chat"
      }
    }
  }
}
```

Once connected, your AI assistant will automatically call `check_cultural_risk` before drafting or sending messages to Hong Kong, Mainland China, or Taiwan contacts.

---

## 🛠️ Standalone Python Usage

You can also import the risk engine directly into your Python backend or agent pipeline:

```python
from guard import analyze_cultural_risk

result = analyze_cultural_risk(
    message="Hi David, we cannot accept your 30% discount request.",
    target_locale="CN",
    context="B2B price negotiation on WeChat"
)

print(f"Risk Score: {result['risk_score']}")
print(f"Recommended Rewrite: {result['rewritten_options']['warm_relationship']}")
```

---

## 🗺️ Roadmap & Enterprise Cloud API

- [x] **Greater China Module (`HK` / `CN` / `TW`)**: *Mianzi* protection, hierarchy checks, and strict tri-regional terminology segregation.
- [ ] **Southeast Asia Module (`SG` / `MY` / `ID`)**: Multicultural communication norms and indirect refusal handling.
- [ ] **Middle East / GCC Module (`AE` / `SA`)**: Ramadan timing etiquette, honorifics, and high-context relationship framing.
- [ ] **Hosted Enterprise Guardrail API**: Zero-setup REST API with real-time cultural slang updates, compliance audit logs, and team dashboards *(Coming Soon)*.

---

## 🤝 Contributing

Cultural nuances evolve fast. Found a regional taboo or localized business phrase we missed? Open an Issue or submit a Pull Request to `greater_china_rules.md`!

## 📄 License

MIT License — free for personal and commercial integration.
