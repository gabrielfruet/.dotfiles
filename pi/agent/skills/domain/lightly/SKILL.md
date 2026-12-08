---
name: lightly
description: Use when working on anything Lightly AG — code in lightly-train, lightly-ssl or LightlyStudio, Studio planning in Linear (team STU, preplanning docs, backlog, estimates), the Linear cycle rollover split, asking for review on a lightly-studio PR, or benchmark jobs on the Slurm cluster. Load whenever the working directory is under ~/dev/lightly/.
---

# Lightly

Gabriel's work at Lightly AG. This file routes; each reference holds the rules
for one kind of task. Read only the one the task needs.

| Task | Read |
|---|---|
| Change code in lightly-train or lightly-ssl: transform, loss, model, method, package, task model, config, docs page, example | `references/repos.md` |
| File or edit a Studio issue, pick its Type, project or cycle, propose or close a project | `lightly-exp:linear-lightly-studio` skill first, then `references/linear.md` |
| Gabriel's backlog doc, issue lines, estimates, customer requests, merging duplicates, writing to Linear docs | `references/linear.md` |
| Cycle ends: split unfinished issues across the boundary | `references/cycle-rollover.md` |
| Ask for review on a lightly-ai/lightly-studio PR | `references/studio-review.md` |
| Submit, watch or fix a Slurm benchmark job on the cluster | `references/cluster.md` |

Linear commands come from the `linear-cli` skill. PR mechanics come from
`pr-workflow`.
