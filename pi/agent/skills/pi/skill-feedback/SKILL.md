---
name: skill-feedback
description: >-
  Capture-only log of user corrections to how a skill behaved — its output, its
  process, its rules. Use when the user pushes back on what a skill produced or
  on a step it skipped, and the correction should outlive the session. Also use
  for "consolidate <skill> feedback", the approval-gated pass that folds entries
  back into the skill files. Not for PR review comments; pr-workflow owns those.
---

1. **Append an entry** whenever the user corrects how a skill behaved. Record
   what happened, propose nothing, edit no skill file.
2. **Never read `entries/` while working.** A rule that is not in a skill file is
   not in force. Entries do nothing until consolidation folds them in.

## Entry format

One file per entry, at `entries/<skill-name>/YYYY-MM-DD-<slug>.md`:

```markdown
---
date: 2026-08-13
scope: pr-description
---

## What the agent did

<what it did or wrote, verbatim>

## What the user said

<their exact words, verbatim>

## Why it failed

<one of: skill never loaded / rule not in context / in context, file never
read / read and not applied — plus the line of evidence>
```

`<skill-name>` is the skill's directory name. `scope` narrows the target inside
it — a channel file, a workflow step — dropped when the correction hits the whole
skill.

Write `Why it failed` as a mechanism, never a fix: which of the four states the
skill was in, and the evidence that puts it there. Check the transcript first:
a Skill call or a read of its SKILL.md. No load means "skill never loaded",
whatever the skill's text says.

After appending, count that skill's pending entries. At 3 or more, end your
reply with one line: "<skill> has N pending entries, consolidate?" Consolidation cannot tell a
repeat from a first offence without it. Those three sections and nothing else:
no proposed rule change, no diff, no analysis. An entry that argues for a fix
has stopped being evidence.

## Consolidation

On request only, e.g. "consolidate human-voice feedback".

1. Read `entries/<skill>/`, and grep the other skills' entries and `applied/`
   for the same habit. A habit seen across skills gets one fix in the skill
   every session loads. A habit already in `applied/` is a repeat: the last
   fix failed.
2. Propose one diff per affected file. Entries on one habit become one rule;
   group them by `Why it failed`, not by symptom. When that section says the rule
   was in context — read or not — more words will not fix it. Propose the
   structural change instead: a hook, a command that produces the number, or
   deleting the framing that made the rule read as optional. Run it as an
   experiment: an end date, a log, and an off switch. Rewriter subagents were
   tried and rejected as too slow. When it says "skill never loaded", fix the
   loading (a CLAUDE.md line, a SessionStart hook, a router row), not the
   skill text. Say which entries show the repeat.
   Before adding a rule, check whether it supersedes or duplicates an existing
   one — replace the old text rather than adding beside it. Don't bloat: keep the
   diff no longer than the correction needs — there's no line count to hit.
   Write every rule as an imperative: "Do X", "Never Y". "Prefer X" and
   "consider Y" read as optional and get skipped.
   Show each proposal as before/after: one real quote of what the agent
   wrote, what the user wanted, then the rule diff.
3. Wait for approval; `APPEND_SYSTEM.md` requires it before any skill edit.
4. Apply, `mv` each entry to `applied/<skill>/`, remove the emptied directory.

Archived, not deleted: the archive tells you later whether a rule came from real
friction or from a theory. The `.gitignore` in each keeps all of it out of git.
