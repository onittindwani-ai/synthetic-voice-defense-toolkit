---
description: Score a payment request I am unsure about and tell me the next safe step
---

Use the skill voice-wire-defense. I will describe a payment request. Ask me the 12 questions from `python3 tools/payment_request_scorecard.py --list-questions` in plain words.
Save my answers in a JSON file in a scratch folder, run `python3 tools/payment_request_scorecard.py --answers <file>`, and read me the level, the reasons and the next safe step.
Then open the matching verification script and fill in the brackets with my names. Do not say the request is safe, and do not contact anyone.
