# Contents (every counted part, so the numbers can be checked)

Count command for each promised part, run from the kit folder:

```
ls checks | wc -l                 # 12 wire checks
ls verification-scripts | wc -l   # 8 verification scripts
ls recall-plan | wc -l            # 1 recall plan
python3 tools/validate_kit.py --counts
```

## 12 wire checks (`checks/`)

| No. | File | Reel check |
| --- | --- | --- |
| 01 | `01-send-confidential-requests-to-a-second-person.md` | first |
| 02 | `02-call-the-payee-on-a-number-you-find-yourself.md` | second |
| 03 | `03-ask-your-bank-how-a-wire-recall-works.md` | third |
| 04 | `04-agree-a-code-word-or-private-question.md` | |
| 05 | `05-verify-changed-bank-details.md` | |
| 06 | `06-hold-the-first-payment-to-a-new-payee.md` | |
| 07 | `07-slow-down-urgent-large-payments.md` | |
| 08 | `08-a-voice-or-video-call-is-not-proof.md` | |
| 09 | `09-check-sender-domains-and-e-signature-requests.md` | |
| 10 | `10-ask-your-bank-for-dual-approval-and-limits.md` | |
| 11 | `11-train-the-people-who-can-send-wires.md` | |
| 12 | `12-keep-a-log-of-every-wire-request.md` | |

## 8 verification scripts (`verification-scripts/`)

| No. | File |
| --- | --- |
| 01 | `01-call-the-ceo-back-on-a-known-number.md` |
| 02 | `02-ask-a-finance-person-to-double-check.md` |
| 03 | `03-verify-a-changed-vendor-bank-detail.md` |
| 04 | `04-verify-a-lawyer-or-escrow-request.md` |
| 05 | `05-call-your-bank-to-hold-or-recall-a-wire.md` |
| 06 | `06-email-to-staff-about-payment-rules.md` |
| 07 | `07-script-for-the-person-who-gets-a-secret-deal-call.md` |
| 08 | `08-ten-minute-staff-role-play.md` |

## 1 recall plan (`recall-plan/`)

`recall-plan.md`, the first hour after a fraudulent wire. Its worksheet is `templates/recall-worksheet.md`.

## Other parts

| Part | File |
| --- | --- |
| Scorecard tool | `tools/payment_request_scorecard.py` |
| Kit checker | `tools/validate_kit.py` |
| Case in plain words | `docs/the-voice-fraud-case.md` |
| Guides | `docs/00-START-HERE.md`, `01-HOW-TO-USE.md`, `02-THE-THREE-KEY-CHECKS.md`, `03-BRIEF-CLAUDE.md`, `04-HONEST-LIMITS.md`, `GLOSSARY.md` |
| Sources and unverified list | `docs/SOURCES.md` |
| Templates | `templates/payment-policy-one-page.md`, `recall-worksheet.md`, `wire-request-log.csv`, `wire-request-log-SAMPLE.csv` |
| Prompts | `prompts/00-QUICK-START.md`, `01-RUN-THE-12-CHECKS.md`, `02-SCORE-A-PAYMENT-REQUEST.md`, `03-FIRST-HOUR-AFTER-A-FRAUD.md` |
| Sample requests | `sample-data/requests/01` to `06` (made up) |
| Worked example | `examples/01-secret-deal-example.md` |
| Claude Code skill and commands | `.claude/skills/voice-wire-defense/SKILL.md`, `.claude/commands/` (3 commands) |
| Tests | `tests/test_scorecard.py`, `tests/test_kit_structure.py` |
| CI | `.github/workflows/test.yml` |
