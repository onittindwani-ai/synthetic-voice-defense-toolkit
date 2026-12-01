# How to use the kit

Not financial or legal advice.

## Three ways

**1. A payment request just arrived and you are not sure.** Run the scorecard first (the commands are below), then follow its "Read next" line. Then use the verification scripts word for word.

**2. You have an hour and want to be ready.** Do the 30 minute plan in `docs/00-START-HERE.md`, then work through the 12 checks in order. Each check lists what to do, how you know it passed, and what to do if it fails.

**3. Money already left.** Open `recall-plan/recall-plan.md` and start at minute 0.

## The scorecard

It asks 12 yes or no questions about a request and gives LOW, MEDIUM, HIGH or STOP, plus the next safe step. It runs on your computer, makes no network calls, and stores nothing. The weights are this kit's own judgement from the red flags in the sources. They are not a tested fraud model, so treat the result as a prompt to check, not a verdict.

Commands (from the kit folder, Python 3.9 or newer, nothing to install):

```
python3 tools/payment_request_scorecard.py --list-questions
python3 tools/payment_request_scorecard.py --sample
python3 tools/payment_request_scorecard.py --answers sample-data/requests/03-changed-bank-details.json
python3 tools/payment_request_scorecard.py --answers my-request.json --json
python3 tools/payment_request_scorecard.py
```

The last command asks the questions one by one, and only works in a terminal. To use it with your own request, copy a file from `sample-data/requests/`, change the true and false values, and run it with `--answers`.

## The log

Copy `templates/wire-request-log.csv` and add a row for every payment request (check 12). `templates/wire-request-log-SAMPLE.csv` shows made up rows.

## The validator

`python3 tools/validate_kit.py` confirms the kit still has 12 checks, 8 scripts and 1 recall plan, with every required section, and that no dash characters or private details have crept in. Run it after you edit anything.

## Tests

```
python3 -m unittest discover -s tests
```

They run offline, in a few seconds.
