# Synthetic Voice Defense Toolkit

**Stop a payment ordered by a fake voice, and know exactly what to do in the first hour if money already left.**

Prosecutors say three people used AI to mimic CEOs' voices and, at times, faces on phone and video calls, and took at least about $129 million from companies. This kit gives any business owner, including people who know nothing about AI, **12 wire checks, 8 verification scripts and a recall plan**, plus a scorecard tool and sample data.

Not financial or legal advice. This is an independent kit, not made or endorsed by any bank, vendor or government agency. It lowers the chance of a successful fraud, it cannot promise to stop one or to get money back.

## Start here in 3 minutes

1. Open this folder in Claude Code or Codex (or just read the files).
2. Paste the prompt below. It walks you through everything.
3. Or read `docs/00-START-HERE.md` and do the 30 minute plan.

### Quick start prompt (paste this into Claude Code or Codex)

```
Read CLAUDE.md and docs/00-START-HERE.md in this folder. Then set this toolkit up for my business.
Ask me, one question at a time, who can approve payments, who my second person should be, and which bank we use.
Fill in templates/payment-policy-one-page.md and templates/recall-worksheet.md from my answers (never ask for an account number, password or code).
Then walk me through the 12 checks in checks/, starting with checks 01, 02 and 03.
Do not call, email, pay or change anything for me. You only read files, write files in this folder, and run the offline tools.
When I describe a payment request, run tools/payment_request_scorecard.py and read me the next safe step.
Say "I do not know, ask your bank" whenever a fact is not in this kit.
```

## What is inside (exact counts)

| Part | Count | Where |
| --- | --- | --- |
| Wire checks | **12** | `checks/01` to `checks/12` |
| Verification scripts (word for word what to say or send) | **8** | `verification-scripts/01` to `08` |
| Recall plan (the first hour after a fraudulent wire) | **1** | `recall-plan/recall-plan.md` |
| Payment request scorecard (12 yes or no questions) | 1 tool | `tools/payment_request_scorecard.py` |
| Kit checker (counts and hygiene) | 1 tool | `tools/validate_kit.py` |
| The real case in plain words, with sources | 1 doc | `docs/the-voice-fraud-case.md` |
| Sample payment requests (made up) | 6 | `sample-data/requests/` |
| Templates (policy, recall worksheet, request log, sample log) | 4 | `templates/` |
| Paste in prompts for Claude Code or Codex | 4 | `prompts/` |
| Tests (offline) | 47 | `tests/` |
| Claude Code skill and slash commands | 1 skill, 3 commands | `.claude/` |

Every counted part, with its file name, is in `CONTENTS.md`, so anyone can check the numbers.

## The three key checks

1. **Send any payment request marked confidential to a second person before paying** (`checks/01`).
2. **Call the law firm, or any payee, on a number you find yourself**, because the lawyer's name was real (`checks/02`).
3. **Ask your bank today how a wire recall works** (`checks/03`). The FBI's 2025 report counts 3,900 incidents handled by its recovery team, $1,163,919,846 attempted theft and $679,013,183 frozen, a "58% Success Rate". That 58% is a share of the dollars, not of the cases, and frozen does not mean returned. See `docs/02-THE-THREE-KEY-CHECKS.md`.

## Try the scorecard (no install, no internet)

```
python3 tools/payment_request_scorecard.py --sample
python3 tools/payment_request_scorecard.py --answers sample-data/requests/03-changed-bank-details.json
```

It asks 12 yes or no questions about a payment request and prints LOW, MEDIUM, HIGH or STOP and the next safe step. Python 3.9 or newer, standard library only.

## Run the tests

```
python3 -m unittest discover -s tests
python3 tools/validate_kit.py
```

## Honest limits

- Not financial or legal advice. Ask your bank, lawyer and insurer about your own situation.
- The case is a set of charges. The people charged are presumed innocent. The indictment says AI was used to "mimic" voices and images, not "cloned".
- A recall is a request. The 58% FBI figure is about dollars frozen, not returned, in cases the FBI handled.
- The scorecard's weights are this kit's own judgement, not a tested fraud model.
- Items we could not verify are listed in `docs/SOURCES.md` under "UNVERIFIED items". Your bank's exact steps, hours and services are yours to confirm.
- Everything was checked on 2026-11-30. Sources and rules change.
- Offline tests prove the kit's structure and the scorecard's rules. They do not prove a check stops a real fraud.

## Licence

MIT, Copyright (c) 2026 Onit Tindwani. See `LICENSE`.
