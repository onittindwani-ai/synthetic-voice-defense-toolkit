# Quick start prompt

Open this folder in Claude Code or Codex, then paste everything in the box.

```
Read CLAUDE.md and docs/00-START-HERE.md in this folder. Then set this toolkit up for my business.
Ask me, one question at a time, who can approve payments, who my second person should be, and which bank we use.
Fill in templates/payment-policy-one-page.md and templates/recall-worksheet.md from my answers (never ask for an account number, password or code).
Then walk me through the 12 checks in checks/, starting with checks 01, 02 and 03.
Do not call, email, pay or change anything for me. You only read files, write files in this folder, and run the offline tools.
When I describe a payment request, run tools/payment_request_scorecard.py and read me the next safe step.
Say "I do not know, ask your bank" whenever a fact is not in this kit.
```

## What happens

1. The helper asks a few plain questions and fills in your policy page and your bank worksheet.
2. It walks you through the three key checks first.
3. When a payment request worries you, tell it what happened, and it scores it and reads you the exact words to say.

Not financial or legal advice.
