# Worked example: the secret deal request (all made up)

This is a made up story that follows the shape of the case prosecutors describe. The company, people and amounts are invented. No real company is meant. Not financial or legal advice.

## The story

Maya works in accounts at a small manufacturer. At 10:05 on a Tuesday she gets an email through an e-signature service, made to look like it comes from her CEO. It says the company is working on a confidential deal, asks her to sign an NDA, and says to call "our legal representative" on a number it gives, to schedule "a compliance call for later today".

At 11:30 a call comes in on a video app. The face and voice are the CEO's, or close. "Thanks for helping. Please keep this between us until it is announced. The lawyer will give you the details." Then the "lawyer" calls, with a real attorney's name that Maya finds on a real law firm's website. He asks her to wire $2,400,000 to an account at a bank she has never used, today, and not to tell anyone.

## Run it through the scorecard

The answers are in `sample-data/requests/01-secret-deal-wire.json`. The command, run from the kit folder:

```
python3 tools/payment_request_scorecard.py --answers sample-data/requests/01-secret-deal-wire.json
```

Real output (the lines of the "Why" list are the questions Maya answers yes to):

```
RISK LEVEL: STOP   (score 19: 19 risk points minus 0 protection points)

Why:
  - Is the payee someone you have never paid before?
  - Are you told it must be done today or very soon?
  - Are you told to keep it secret, or not to tell your colleagues?
  - Did the request come from a call, text or number you did not already have on file?
  - Is a voice or video call the only proof that it is really your boss or the lawyer?
  - Are you told to pay a lawyer, escrow agent or other third party instead of the person who asked?
  - Did it arrive by email or e-signature message where the sender address looks slightly off, or you have not checked it?
  - Is this kind of payment unusual for your company (size, purpose or timing)?
  - Is the money going to a bank account outside the United States, or to a country you do not normally pay?
  * A request to keep it secret with no second person is always STOP.

Next safe step: Do not pay. Do not reply to the requester. Give the original request to a second person (verification script 02), call the real person back on a number from your own records (verification script 01), and keep every message.
```

## What Maya does, with the kit

1. She says the words from script 07 on the call: "Our company rule is that every payment request goes to a second person, including confidential ones. I will call you back on the number in our directory."
2. She writes down the time, the number and what was said (script 07, step 1) and forwards the original email to Sam, her second person (script 02, check 01).
3. Sam phones the CEO on the mobile number in the staff directory (script 01, check 02). The CEO says: "I never sent that."
4. Sam also phones the law firm's main number, found on its website typed by hand (script 04). The firm confirms the attorney exists, and knows nothing about the matter.
5. They decline the payment, report the email to their IT person, warn the staff with script 06, and add a row to the log (check 12). A made up row is in `templates/wire-request-log-SAMPLE.csv`.

## What went right

- A secret request with no second person scored STOP on its own. The score did not depend on spotting a fake voice.
- Two people, a callback on a number found independently, and the firm's own switchboard decided it. Nobody had to judge a voice.
- The wire was never released, so no recall was needed.

## What went wrong, and what the kit could not do

- The sender's address looked right to Maya at first. The scorecard asked whether she had checked it, and that is the question that matters (check 09), but the tool cannot read the address for her.
- The tool is a prompt, not a detector. It cannot know the CEO did not send the email. The callback did.
- If the wire had already gone out, the scorecard would not help. That is `recall-plan/recall-plan.md`, and checks 03 and 10 should have been done the week before.
- The weights behind the score are this kit's judgement. Another business would set its own numbers.

## Try the same story after the checks

`sample-data/requests/05-secret-deal-after-checks.json` is the same request after a second person looked and the CEO was reached on a number from the directory. It still scores HIGH, never lower, because a secrecy request is never cleared by the checks alone:

```
python3 tools/payment_request_scorecard.py --answers sample-data/requests/05-secret-deal-after-checks.json
```
