#!/usr/bin/env python3
"""Experimental Stop hook: catch chat replies that break i-have-adhd's 80-word default.

Experiment: started 2026-12-11, ends 2026-12-25 (the hook turns itself off after
EXPIRES). Every check is logged to ~/.claude/logs/adhd-length.jsonl so the trial
can be judged on numbers: how often it fired, and whether the user still had to
say "ADHD".

Counts prose words in the final reply, after the last tool call. Code fences and
blockquotes (drafts) don't count. Over the cap, with no "explain" / "walk me
through" in the user's message, it blocks once and asks for a short version.

Off switches: ADHD_LENGTH_HOOK=off, or ADHD_LENGTH_HOOK=log to only log.
"""
import datetime as dt
import json
import os
import re
import sys

LIMIT = 80
EXPIRES = dt.date(2026, 12, 25)
LOG = os.path.expanduser("~/.claude/logs/adhd-length.jsonl")
EXEMPT = re.compile(r"\b(explain|walk me through)\b", re.I)
OPT_OUT = re.compile(r"\b(stop adhd mode|normal mode)\b", re.I)
OPT_IN = re.compile(r"\badhd mode\b|/i-have-adhd", re.I)


def texts(content, kind):
    if isinstance(content, str):
        return [content] if kind == "text" else []
    return [b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == kind]


def has(content, kind):
    return isinstance(content, list) and any(isinstance(b, dict) and b.get("type") == kind for b in content)


def prose_words(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    lines = [l for l in text.splitlines() if not l.lstrip().startswith(">")]
    return len(re.findall(r"\S+", "\n".join(lines)))


def main():
    mode = os.environ.get("ADHD_LENGTH_HOOK", "block")
    if mode == "off" or dt.date.today() > EXPIRES:
        return
    data = json.load(sys.stdin)
    if data.get("stop_hook_active"):
        return
    path = data.get("transcript_path")
    if not path or not os.path.exists(path):
        return

    entries = []
    with open(path) as f:
        for line in f:
            try:
                entries.append(json.loads(line))
            except ValueError:
                pass

    user_msgs, reply, last_user = [], [], ""
    for e in entries:
        if e.get("isSidechain") or e.get("isMeta") or e.get("isCompactSummary"):
            continue
        content = (e.get("message") or {}).get("content")
        if e.get("type") == "user" and not has(content, "tool_result"):
            t = " ".join(texts(content, "text")).strip()
            if t and not t.startswith("<"):
                user_msgs.append(t)
                last_user, reply = t, []
        elif e.get("type") == "assistant":
            reply = [] if has(content, "tool_use") else reply + texts(content, "text")

    opted_out = False
    for t in user_msgs:
        if OPT_OUT.search(t):
            opted_out = True
        elif OPT_IN.search(t):
            opted_out = False

    words = prose_words("\n".join(reply))
    exempt = bool(EXEMPT.search(last_user)) or opted_out
    over = words > LIMIT and not exempt
    blocked = over and mode == "block"

    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a") as f:
        f.write(json.dumps({
            "ts": dt.datetime.now().isoformat(timespec="seconds"),
            "session": data.get("session_id"),
            "words": words, "exempt": exempt, "over": over, "blocked": blocked,
        }) + "\n")

    if blocked:
        print(json.dumps({
            "decision": "block",
            "reason": (
                f"Your last reply had {words} words of prose; i-have-adhd caps chat at {LIMIT} "
                "(code blocks and quoted drafts don't count). Send a short version now: lead "
                "with the decision or next action, one to three sentences, no headers. Don't "
                "apologize and don't mention this check."
            ),
        }))


if __name__ == "__main__":
    main()
