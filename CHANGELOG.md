# Changelog

## 1.0.0 (2026-11-30)

First release.

- 12 wire checks in `checks/`, each with why it matters, steps, how you know it passed, what to do if it fails, sources and a last verified date.
- 8 verification scripts in `verification-scripts/`, word for word.
- 1 recall plan in `recall-plan/` for the first hour after a fraudulent wire, with a worksheet in `templates/`.
- Payment request scorecard (12 yes or no questions) and a kit checker, both standard library Python, offline.
- The case in plain words with sources, from the indictment and the FBI's 2025 report, with "mimic" used as the indictment does.
- 6 made up sample payment requests, 4 templates, 4 paste in prompts, a Claude Code skill and 3 commands, a worked example.
- 47 offline tests (`python3 -m unittest discover -s tests`), run on Python 3.14 and 3.9. CI runs them on Python 3.12.
- Facts checked on 2026-11-30 against the pages listed in `docs/SOURCES.md`. Items that could not be verified are listed there as UNVERIFIED.
- Correction recorded: the FBI's 58% is a share of dollars frozen, not of cases, and frozen is not returned.
