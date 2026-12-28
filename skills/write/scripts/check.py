#!/usr/bin/env python3
"""Flag common AI writing habits in prose, with line numbers.

Usage: check.py [--strict] [FILE ...]     (reads stdin when no file is given)

ERROR  chat or tool leftovers that never belong in finished text
warn   phrases and formatting worth a second look

Exits 1 if there are errors (with --strict, also if there are warnings),
2 if a file can't be read, and 0 otherwise.
"""
import argparse
import re
import sys

ERRORS = [
    ("tool residue", r"oaicite|oai_citation|\bturn\d+(?:search|view|news|image)\d+"
                     r"|utm_source=(?:chatgpt|openai|copilot)|referrer=grok\.com"),
    ("model disclaimer", r"\bas an? (?:AI|large) language model\b"
                         r"|\bas of my last (?:knowledge|training)\b|\bmy last training update\b"),
    ("chat reply", r"\bI hope this helps\b|\byou're absolutely right\b"
                   r"|^\W*(?:certainly|of course|absolutely)!"
                   r"|\bwould you like me to\b|^\W*here(?: is|'s) (?:a|the|your) "
                   r"(?:\w+ )?(?:draft|rewrite|version|breakdown)\b"),
    ("placeholder", r"\bINSERT_[A-Z_]+|\b20\d\d-XX(?:-XX)?\b|example\.com/(?:source|article)\w*"
                    r"|\[(?:your|insert|describe|add|link to)\b[^\]\n]*\](?!\()"),
]

WARNINGS = [
    ("inflated significance",
     r"\b(?:is|as|stands as) an? (?:\w+ )?(?:testament|reminder)\b|\bindelible mark\b"
     r"|\b(?:pivotal|crucial|vital|key|significant) (?:role|moment|turning point)\b"
     r"|\bturning point\b|\bsetting the stage for\b|\bevolving landscape\b|\bdeeply rooted\b"
     r"|\breflects? (?:the |a )?(?:broader|wider|growing)\b"
     r"|\b(?:shaped|contributed to)(?: \w+)? (?:discussions?|debates?|conversations?)\b"),
    ("tacked-on analysis",
     r", (?:thereby |thus |further )?(?:highlighting|underscoring|emphasizing|emphasising"
     r"|reflecting|symbolizing|showcasing|fostering|cultivating|ensuring|enhancing"
     r"|contributing to|demonstrating|solidifying|marking)\b"),
    ("vague authority",
     r"\b(?:experts|observers|critics|scholars|analysts|researchers) (?:\w+ )?"
     r"(?:argue|note|noted|say|suggest|believe|agree|cited)\b|\bindustry reports\b"
     r"|\bseveral (?:sources|publications)\b"),
    ("vague connection", r"\b(?:is|was|are|were|became) (?:\w+ )?(?:associated|connected) with\b"
                         r"|\bin connection with\b"),
    ("narrated source",
     r"\b(?:website|profile|records?|database|biography|listings?|filings?) "
     r"(?:identif(?:y|ies)|lists?|describes?) (?:him|her|them|it|the)\b"
     r"|\b(?:active|strong) (?:digital|online|social media) presence\b"),
    ("challenges formula", r"\bdespite (?:these|its|their|this)\b[^.\n]*"
                           r"\b(?:challenges?|continues?)\b|\bfaces? (?:several|numerous|many) challenges\b"),
    ("reflexive caveat",
     r"\bshould be (?:treated|understood|presented|regarded) as\b"
     r"|\b(?:does|do) not (?:by (?:itself|themselves) )?establish\b"
     r"|\bbased on (?:the )?available information\b"
     r"|\bnot (?:widely|extensively|publicly) (?:available|documented|disclosed)\b"
     r"|\bit(?:'s| is) (?:important|crucial|worth) (?:to (?:note|remember)|noting)\b"),
    ("avoids is/has", r"\b(?:serv|function|stand|operat|act)(?:es|s|ed|ing)? as an?\b|\bstood as an?\b"
                      r"|\bboast(?:s|ed|ing)?\b|\bholds the distinction\b"),
    ("negative parallelism",
     r"\bnot (?:just|only|merely|simply)\b[^.\n]*?(?:\bbut\b|[,;\u2014-] ?it's\b)"
     r"|\b(?:isn't|is not|aren't|wasn't|it's not) (?:just |only |merely |about )?[^.,;\n]{1,60}"
     r"[,;.\u2014] ?(?:it's|it is|they're)\b|\brather than\b"),
    ("closing summary", r"^\W*(?:in summary|in conclusion|overall)\b"),
    ("brochure language", r"\bnestled\b|\bin the heart of\b|\bbreathtaking\b|\brich (?:cultural )?"
                          r"(?:heritage|tapestry|history)\b|\bdiverse array\b|\bgroundbreaking\b"),
    ("AI vocabulary",
     r"(?:^|(?<=[.!?] ))additionally\b|\balign(?:s|ed|ing)? with\b|\bbolster(?:s|ed|ing)?\b"
     r"|\bcrucial\b|\bdeep dive\b|\bdelv(?:e|es|ed|ing)\b|\bemphasizing\b|\benduring\b"
     r"|\benhanc(?:e|es|ed|ing)\b|\bfoster(?:s|ed|ing)?\b|\bgarner(?:s|ed|ing)?\b"
     r"|\bhighlight(?:s|ed|ing)\b|\binterplay\b|\bintrica(?:te|cies)\b|\bmeticulous(?:ly)?\b"
     r"|\bpivotal\b|\brobust\b|\bshowcas(?:e|es|ed|ing)\b|\btapestry\b|\btestament\b"
     r"|\bunderscor(?:e|es|ed|ing)\b|\bvibrant\b"),
]

EMOJI = "[\U0001F300-\U0001FAFF\u2600-\u27BF]"
FORMAT = [
    ("emoji as formatting", rf"^\s*(?:#+|[-*+]|\d+\.)\s+{EMOJI}"),
    ("bold-label bullet", r"^\s*(?:[-*+]|\d+\.)\s+\*\*[^*\n]+(?::\*\*|\*\*:)"),
]


def compile_all(rules):
    return [(name, re.compile(p, re.I)) for name, p in rules]


ERRORS, WARNINGS, FORMAT = map(compile_all, (ERRORS, WARNINGS, FORMAT))


def blank(match):
    return re.sub(r"[^\n]", " ", match.group())


def strip_code(text):
    """Blank out code and front matter, keeping line and column positions."""
    text = re.sub(r"\A---\n.*?\n---(?=\n|\Z)", blank, text, flags=re.S)
    text = re.sub(r"^[ \t]*(`{3,}|~{3,}).*?(?:^[ \t]*\1[`~]*[ \t]*$|\Z)", blank, text,
                  flags=re.S | re.M)
    return re.sub(r"`[^`\n]+`", blank, text)


def check(text):
    """Return [(line, level, rule, excerpt)] sorted by line."""
    text = strip_code(text.replace("\u2019", "'"))
    found = []
    for number, line in enumerate(text.split("\n"), 1):
        for level, rules in (("ERROR", ERRORS), ("warn", WARNINGS), ("warn", FORMAT)):
            taken = []
            for name, pattern in rules:
                for m in pattern.finditer(line):
                    # Report a phrase once, under the first rule that catches it.
                    if any(m.start() < end and start < m.end() for start, end in taken):
                        continue
                    taken.append(m.span())
                    excerpt = m.group().strip(" ,.")
                    found.append((number, level, name,
                                  excerpt if len(excerpt) <= 70 else excerpt[:67] + "..."))
    words = len(re.findall(r"\w+", text))
    dashes = text.count("\u2014")
    if dashes >= 3 and dashes * 100 > words:
        found.append((1, "warn", "em dash density", f"{dashes} in {words} words"))
    return sorted(found, key=lambda item: item[0])


def main():
    parser = argparse.ArgumentParser(description="Flag common AI writing habits in prose.")
    parser.add_argument("files", nargs="*", metavar="FILE")
    parser.add_argument("--strict", action="store_true", help="exit 1 on warnings too")
    args = parser.parse_args()

    errors = warnings = 0
    for path in args.files or ["-"]:
        try:
            if path == "-":
                text = sys.stdin.read()
            else:
                with open(path, encoding="utf-8") as handle:
                    text = handle.read()
        except (OSError, UnicodeDecodeError) as problem:
            print(f"{path}: {problem}", file=sys.stderr)
            return 2
        for line, level, name, excerpt in check(text):
            errors += level == "ERROR"
            warnings += level == "warn"
            print(f"{'stdin' if path == '-' else path}:{line}: {level} [{name}] {excerpt}")
    print(f"{errors} error(s), {warnings} warning(s)")
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
