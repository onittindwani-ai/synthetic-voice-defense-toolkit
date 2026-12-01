# How to brief Claude Code or Codex

You do not need to be technical. Open this folder in Claude Code or Codex and paste the prompt from `prompts/00-QUICK-START.md`. This page explains what the helper will and will not do.

## What the helper does for you

- Walks you through the 12 checks, one at a time, and asks what you have in place.
- Fills in your one page payment policy and your recall worksheet from your answers.
- Runs the scorecard on a payment request you describe, and reads you the result.
- Reads out the verification script you need, with your names and numbers in the brackets.
- Keeps the request log tidy.

## What the helper never does

- It never calls, emails, texts or pays anyone, and never touches your bank or email. You do that.
- It never asks for a password, account number, card number or code, and never stores one. If you paste one by mistake, it tells you to change it.
- It never changes a setting in any account without your clear yes, and this kit never needs one.
- It never decides that a request is safe. It gives you a risk level and the next safe step.
- It never claims to tell a real voice from a fake one.

## What you should give it

Plain descriptions: "a man who sounds like our CEO called and said there is a confidential deal". Leave out full account numbers.

## Rules for the helper (copy of CLAUDE.md)

1. Nothing in this kit sends anything or contacts anyone.
2. Use only the numbers and rules in the kit and in `docs/SOURCES.md`. Do not invent a menu path, a bank feature, a time limit or a statistic.
3. When you do not know, say "I do not know, check your own bank or ask a professional".
4. Not financial or legal advice.

## If something looks wrong

Run `python3 tools/validate_kit.py` and `python3 -m unittest discover -s tests`. Both should finish without errors.
