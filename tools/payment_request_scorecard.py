#!/usr/bin/env python3
"""Payment request scorecard: answer 12 yes or no questions about a payment request.

It prints a risk level (LOW, MEDIUM, HIGH or STOP) and the next safe step, and it points to the
kit's checks and verification scripts. It never sends, pays, calls or stores anything.
It makes no network calls. Python 3.9 or newer, standard library only.

The weights are this kit's own judgement, built from the red flags in the sources in
docs/SOURCES.md. They are not a tested or validated fraud model. When in doubt, take the safer step.
Not financial or legal advice.

Usage:
  python3 tools/payment_request_scorecard.py --list-questions
  python3 tools/payment_request_scorecard.py --sample
  python3 tools/payment_request_scorecard.py --answers sample-data/requests/01-secret-deal-wire.json
  python3 tools/payment_request_scorecard.py --answers my-request.json --set callback_done=yes
  python3 tools/payment_request_scorecard.py --answers my-request.json --json
  python3 tools/payment_request_scorecard.py            (asks the questions, only in a terminal)

An answers file is a JSON object with the question ids as keys and true or false as values.
Keys that start with an underscore are notes and are ignored.
Exit codes: 0 done, 2 the input could not be understood.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional

KIT_ROOT = Path(__file__).resolve().parent.parent
SAMPLE_FILE = KIT_ROOT / "sample-data" / "requests" / "01-secret-deal-wire.json"

# kind "risk" adds its weight to the score when the answer is yes.
# kind "protect" subtracts its weight when the answer is yes.
QUESTIONS: List[Dict] = [
    {"id": "new_payee", "kind": "risk", "weight": 2,
     "ask": "Is the payee someone you have never paid before?",
     "pointer": "check 06 (hold the first payment to a new payee)"},
    {"id": "changed_details", "kind": "risk", "weight": 3,
     "ask": "Are the bank details different from the last payment to this payee?",
     "pointer": "check 05 and verification script 03 (verify changed bank details)"},
    {"id": "urgency", "kind": "risk", "weight": 2,
     "ask": "Are you told it must be done today or very soon?",
     "pointer": "check 07 (slow down urgent large payments)"},
    {"id": "secrecy", "kind": "risk", "weight": 4,
     "ask": "Are you told to keep it secret, or not to tell your colleagues?",
     "pointer": "check 01 and verification script 07 (second person, secret deal call)"},
    {"id": "unknown_number", "kind": "risk", "weight": 2,
     "ask": "Did the request come from a call, text or number you did not already have on file?",
     "pointer": "check 02 and verification script 01 (call back on a number you find)"},
    {"id": "voice_or_video_only", "kind": "risk", "weight": 2,
     "ask": "Is a voice or video call the only proof that it is really your boss or the lawyer?",
     "pointer": "check 08 (a voice or video call is not proof)"},
    {"id": "third_party_payee", "kind": "risk", "weight": 2,
     "ask": "Are you told to pay a lawyer, escrow agent or other third party instead of the person who asked?",
     "pointer": "check 02 and verification script 04 (verify a lawyer or escrow request)"},
    {"id": "lookalike_email", "kind": "risk", "weight": 2,
     "ask": "Did it arrive by email or e-signature message where the sender address looks slightly off, or you have not checked it?",
     "pointer": "check 09 (sender addresses and e-signature requests)"},
    {"id": "unusual_for_you", "kind": "risk", "weight": 2,
     "ask": "Is this kind of payment unusual for your company (size, purpose or timing)?",
     "pointer": "check 01 (second person for unusual payments)"},
    {"id": "foreign_account", "kind": "risk", "weight": 1,
     "ask": "Is the money going to a bank account outside the United States, or to a country you do not normally pay?",
     "pointer": "check 06 (hold the first payment to a new payee)"},
    {"id": "callback_done", "kind": "protect", "weight": 4,
     "ask": "Have you called the person back on a number you already had, and they confirmed the request?",
     "pointer": "check 02 (you did it)"},
    {"id": "second_person_checked", "kind": "protect", "weight": 2,
     "ask": "Has a second person, who was not briefed by the requester, looked at the original request?",
     "pointer": "check 01 (you did it)"},
]

QUESTION_IDS = [q["id"] for q in QUESTIONS]

LEVEL_ORDER = {"LOW": 0, "MEDIUM": 1, "HIGH": 2, "STOP": 3}

LEVEL_STEP = {
    "STOP": ("Do not pay. Do not reply to the requester. Give the original request to a second person "
             "(verification script 02), call the real person back on a number from your own records "
             "(verification script 01), and keep every message."),
    "HIGH": ("Hold the payment. Finish check 01 (second person) and check 02 (callback on a number you find "
             "yourself) before anything moves."),
    "MEDIUM": ("Make the callback (check 02) and write the request in your log (check 12) before you pay."),
    "LOW": ("Write it in your log (check 12). If the amount is large for your business, "
            "still use your second person."),
}


class InputError(ValueError):
    """Raised when answers cannot be understood."""


def parse_yes_no(value: object) -> bool:
    """Turn true, false, yes, no, y, n, 1 or 0 into a bool. Anything else is an error."""
    if isinstance(value, bool):
        return value
    text = str(value).strip().lower()
    if text in ("yes", "y", "true", "1"):
        return True
    if text in ("no", "n", "false", "0"):
        return False
    raise InputError("not a yes or no answer: %r" % (value,))


def clean_answers(raw: Dict[str, object]) -> Dict[str, bool]:
    """Keep only real question ids, convert to bool, and require every question to be answered."""
    answers: Dict[str, bool] = {}
    for key, value in raw.items():
        if str(key).startswith("_"):
            continue
        if key not in QUESTION_IDS:
            raise InputError("unknown question id: %s (run --list-questions)" % key)
        answers[key] = parse_yes_no(value)
    missing = [qid for qid in QUESTION_IDS if qid not in answers]
    if missing:
        raise InputError("missing answers for: " + ", ".join(missing))
    return answers


def assess(answers: Dict[str, bool]) -> Dict:
    """Return the score, level, reasons and next steps. Pure function, no input or output."""
    risk_points = 0
    protect_points = 0
    reasons: List[str] = []
    pointers: List[str] = []
    for q in QUESTIONS:
        if not answers[q["id"]]:
            continue
        if q["kind"] == "risk":
            risk_points += q["weight"]
            reasons.append(q["ask"])
            pointers.append(q["pointer"])
        else:
            protect_points += q["weight"]
    score = max(0, risk_points - protect_points)

    level = "LOW"
    if score >= 2:
        level = "MEDIUM"
    if score >= 4:
        level = "HIGH"
    if score >= 8:
        level = "STOP"

    notes: List[str] = []
    # Rules that a protection answer can never cancel.
    if answers["secrecy"] and not answers["second_person_checked"]:
        level = "STOP"
        notes.append("A request to keep it secret with no second person is always STOP.")
    elif answers["secrecy"] and LEVEL_ORDER[level] < LEVEL_ORDER["HIGH"]:
        level = "HIGH"
        notes.append("A secrecy request is never lower than HIGH, even after a second person looked.")
    if answers["changed_details"] and not answers["callback_done"] and LEVEL_ORDER[level] < LEVEL_ORDER["HIGH"]:
        level = "HIGH"
        notes.append("Changed bank details with no callback are never lower than HIGH.")

    return {
        "score": score,
        "risk_points": risk_points,
        "protection_points": protect_points,
        "level": level,
        "reasons": reasons,
        "notes": notes,
        "next_step": LEVEL_STEP[level],
        "see": sorted(set(pointers)),
    }


def format_report(result: Dict) -> str:
    lines = []
    lines.append("RISK LEVEL: %s   (score %d: %d risk points minus %d protection points)" % (
        result["level"], result["score"], result["risk_points"], result["protection_points"]))
    if result["reasons"]:
        lines.append("")
        lines.append("Why:")
        for reason in result["reasons"]:
            lines.append("  - " + reason)
    for note in result["notes"]:
        lines.append("  * " + note)
    lines.append("")
    lines.append("Next safe step: " + result["next_step"])
    if result["see"]:
        lines.append("")
        lines.append("Read next: " + "; ".join(result["see"]))
    lines.append("")
    lines.append("This score is a prompt to check, not a verdict. Not financial or legal advice.")
    return "\n".join(lines)


def load_answers_file(path: Path) -> Dict[str, object]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise InputError("file not found: %s" % path)
    except json.JSONDecodeError as err:
        raise InputError("not valid JSON: %s (%s)" % (path, err))
    if not isinstance(data, dict):
        raise InputError("the answers file must be a JSON object")
    return data


def apply_overrides(raw: Dict[str, object], sets: List[str]) -> Dict[str, object]:
    merged = dict(raw)
    for item in sets:
        if "=" not in item:
            raise InputError("--set needs id=yes or id=no, got %r" % item)
        key, value = item.split("=", 1)
        merged[key.strip()] = value.strip()
    return merged


def ask_interactively() -> Dict[str, object]:
    print("Answer yes or no. Nothing you type is stored or sent anywhere.\n")
    raw: Dict[str, object] = {}
    for q in QUESTIONS:
        while True:
            reply = input(q["ask"] + " [y/n] ").strip().lower()
            if reply in ("y", "yes", "n", "no"):
                raw[q["id"]] = reply
                break
            print("Please type y or n.")
    return raw


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Score a payment request with 12 yes or no questions. Offline, nothing is sent.")
    parser.add_argument("--answers", help="a JSON file of answers (see sample-data/requests)")
    parser.add_argument("--set", action="append", default=[], metavar="ID=yes|no",
                        help="set or override one answer, can be repeated")
    parser.add_argument("--sample", action="store_true", help="run the bundled secret deal example")
    parser.add_argument("--list-questions", action="store_true", help="print the 12 questions and ids")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_questions:
        for q in QUESTIONS:
            print("%-24s %-8s %s" % (q["id"], q["kind"] + " " + str(q["weight"]), q["ask"]))
        return 0

    try:
        if args.sample:
            raw = load_answers_file(SAMPLE_FILE)
        elif args.answers:
            raw = load_answers_file(Path(args.answers))
        elif args.set:
            raw = {}
        elif sys.stdin.isatty():
            raw = ask_interactively()
        else:
            parser.print_help()
            print("\nNo answers given and no terminal to ask in. Use --answers, --set or --sample.",
                  file=sys.stderr)
            return 2
        raw = apply_overrides(raw, args.set)
        answers = clean_answers(raw)
    except InputError as err:
        print("Error: %s" % err, file=sys.stderr)
        return 2

    result = assess(answers)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
