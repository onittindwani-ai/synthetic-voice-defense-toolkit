# Score a payment request

Paste this when a payment request worries you. Replace the text in brackets.

```
Use the skill voice-wire-defense. A payment request worries me: [describe what happened in your own words, without full account numbers].
Ask me the 12 questions from tools/payment_request_scorecard.py in plain words, one or two at a time.
Save my answers as a JSON file in a scratch folder, and run python3 tools/payment_request_scorecard.py --answers <that file>.
Read me the risk level, the reasons and the next safe step.
Then open the matching verification script from verification-scripts/ and fill in the brackets using my names.
Do not tell me the request is safe, and do not contact anyone. I will make the calls myself.
```

The scorecard is a prompt to check, not a verdict. Not financial or legal advice.
