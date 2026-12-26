"""
CultureGuard MCP — Standard MCP Server Interface.

Wraps `guard.analyze_cultural_risk` as a standard MCP tool named
`check_cultural_risk` so Claude Desktop, Cursor, or any MCP-compatible
agent can call it automatically before sending business messages to
Greater China counterparts.

Run standalone:
    python mcp_server.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure `guard.py` next to this file is importable regardless of CWD.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp.server.fastmcp import FastMCP  # noqa: E402

from guard import analyze_cultural_risk  # noqa: E402

mcp = FastMCP("CultureGuard MCP")


@mcp.tool()
def check_cultural_risk(
    message: str,
    target_locale: str = "HK",
    context: str = "General B2B",
) -> dict:
    """Check a draft business message for Greater China cultural risk BEFORE sending.

    Use this tool BEFORE sending any WeChat, WhatsApp, LINE, or email message to a
    counterpart in Hong Kong, Mainland China, or Taiwan. It detects cultural taboos
    (public loss of face, hierarchy violations, locale terminology mismatches,
    direct "no" to a client, threat language) and returns three rewritten safe
    alternatives in the recipient's authentic local style.

    Args:
        message: The exact draft message the agent intends to send.
        target_locale: Recipient region. One of:
            - "HK": Hong Kong (Traditional Chinese + English code-switching,
              WhatsApp/Email friendly, pragmatic tone).
            - "CN": Mainland China (Simplified Chinese, warm/cooperative
              "合作共赢" tone, WeChat friendly).
            - "TW": Taiwan (Traditional Chinese Taiwan usage, soft polite tone,
              strict avoidance of Mainland vocabulary).
            Defaults to "HK".
        context: Short scenario description to calibrate tone, e.g.
            "Chasing overdue invoice in WhatsApp group",
            "Rejecting a price-cut request from a VP",
            "Correcting a client's data error in a group thread".
            Defaults to "General B2B".

    Returns:
        dict with keys:
            - risk_score (int 0-100): cultural risk level of the draft.
            - target_locale (str): normalized locale code.
            - triggered_taboos (list of dicts): each entry has `rule`
              (UPPER_SNAKE_CASE id), `severity` (low|medium|high), and
              `explanation`.
            - rewritten_options (dict): three safe alternatives —
              `warm_relationship` (softest), `professional_pragmatic`
              (businesslike), `subtle_push` (polite but firm).

    Behavior:
        - Returns risk_score 0-20 for a clean message.
        - Returns risk_score 81-100 for catastrophic failures such as publicly
          `@`-ing a client about an error in a group thread.
        - Always returns three locale-authentic rewrites, each ending with a
          clear polite next step.
    """
    return analyze_cultural_risk(
        message=message,
        target_locale=target_locale,
        context=context,
    )


if __name__ == "__main__":
    mcp.run()
