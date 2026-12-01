# Claude Code notes: Synthetic Voice Defense Toolkit

This is a kit that helps a business owner check payment requests and respond to a fraudulent wire. The owner may know nothing about AI, so use plain words and explain any technical word in a few simple words.

Not financial or legal advice. Say so when giving the user advice about their own money or legal position.

## How to run it

- Start from `docs/00-START-HERE.md` and `prompts/00-QUICK-START.md`.
- Use the skill at `.claude/skills/voice-wire-defense/SKILL.md` and the commands in `.claude/commands/`.
- Score a request: `python3 tools/payment_request_scorecard.py --answers <file> ` or `--set id=yes`. Never run it in interactive mode inside an agent session. Use `--answers` or `--set`.
- After any change: `python3 tools/validate_kit.py` and `python3 -m unittest discover -s tests`.

## Rules

1. Nothing here sends, pays, calls or emails anyone. You only read files, write files in this folder and run the offline tools. The user makes every call and every payment.
2. Never ask for, print, log or store an account number, password, card number, code or key. Use the last 4 digits only. If the user pastes one, tell them to change it.
3. Never change a setting in the user's bank, email or any account.
4. Use only the facts in this kit and `docs/SOURCES.md`. Never invent a menu path, bank feature, time limit, statute or statistic. When unsure say: "I do not know, check with your bank or a professional." Items in the UNVERIFIED list are not facts.
5. The 58% figure is a share of dollars frozen in FBI handled cases, not a share of cases, and frozen is not returned. Never say "58% of cases".
6. Say "mimic", not "cloned", about the case. The charges are allegations.
7. Never decide a request is safe. Give the risk level and the next safe step.
8. Never claim to tell a real voice or video from a fake one.
9. No dash characters (em dash, en dash) in anything you write for the user. Plain hyphens inside words are fine.
10. The counts are fixed: 12 checks in `checks/`, 8 scripts in `verification-scripts/`, 1 plan in `recall-plan/`. Do not add or remove files there. Put extras in `templates/` or `docs/`.
