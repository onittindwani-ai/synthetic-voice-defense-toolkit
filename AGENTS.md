# Agent notes (Codex and other agents)

Same rules as `CLAUDE.md`, short version.

- Purpose: help a business owner stop a payment ordered by a fake voice, and run the first hour after a fraudulent wire. Not financial or legal advice.
- Read `docs/00-START-HERE.md`, then use `prompts/00-QUICK-START.md`.
- Run offline only: `python3 tools/payment_request_scorecard.py --answers <file>` (never interactive), `python3 tools/validate_kit.py`, `python3 -m unittest discover -s tests`.
- Never send, call, pay, email or change settings. Never ask for or store account numbers, passwords, cards or codes.
- Use only facts in this kit and `docs/SOURCES.md`. When unsure, say you do not know and send the user to their bank or a professional.
- 58% (FBI) is a share of dollars frozen, not of cases, and frozen is not returned.
- Say "mimic", not "cloned". The charges are allegations.
- No dash characters in text for the user. Keep the counts: 12 checks, 8 scripts, 1 recall plan.
