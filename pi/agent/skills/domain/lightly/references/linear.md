# Lightly Linear

Gabriel's own rules for LightlyStudio work in Linear. The team's shared process (teams, Types,
templates, projects, where an issue goes in the cycle) lives in the `lightly-exp:linear-lightly-studio`
skill; follow it first. This file adds only what is Gabriel's. The `linear-cli` skill holds the
commands.

## Where things live

- Each cycle has a doc "Preplanning Cycle Studio Product N", attached to the STU cycle. Team Input
  in it is for topics Gabriel wants to discuss.
- Backlog: the doc "Gabriel's Studio backlog" (`e16c361ae161`), under the STU team. Linear has no
  private docs; it is unlisted, not hidden.
- Never assign issues to Gabriel to track them. Tracking happens in the backlog doc.

## Customer requests

Details for the shared skill's "link the customer request" step:

- Includes issues the Linear Slack bot creates. Add it right after the bot replies.
- Body: one line on what the customer hit. Source: the Slack thread or call link.
- Mark it important when the customer is blocked.
- Find the customer with `list_customers`. If it's missing, ask Gabriel, then create it.
- Link the parent only; sub-issues inherit through it.
- Internal work for a customer (instance updates, demo prep) gets none.

## Issue lines

- One line per issue: P level, link, ED, optional note.
- A customer is a note on the line (`customer: First Solar`), never a budget.

```markdown
* Embeddings and embedding plot
  * P0 [LIG-11567](https://linear.app/lightly/issue/LIG-11567) 1ED, customer: First Solar
  * P1 [LIG-11482](https://linear.app/lightly/issue/LIG-11482) 2ED, covers LIG-10637 and LIG-11132
* Getting data in
  * P2 [STU-12](https://linear.app/lightly/issue/STU-12) 4.5ED (STU-14 1, STU-15 2, STU-16 1, STU-17 0.5)
```

## Backlog doc

- Sections: Now, Next, Later, Dropped. Gabriel decides the order; never move an issue between
  sections without asking.
- Inside a section, group by theme. Issue lines as above, then `: note`.
- Notes are Gabriel's opinions. Add only verified facts (likely fixed, rescoped, merged), never a
  judgement.
- An issue added to the next cycle also goes into Next.
- Dropped lists the ID and why: a date, or the issue it merged into.

## Estimates

- Docs keep halves, like 0.5ED. Linear takes whole points on STU and LIG: round 0.5 up to 1.
- When a parent's sub-issues hold the estimate, the doc shows the sum with the breakdown, as
  STU-12 above.
- Propose each estimate with a one-line basis. Write nothing until Gabriel approves; for a batch,
  show an editable widget.
- Before estimating a bug, check git log for a fix that landed after the report.

## Priority

- The doc's P level wins. Linear follows: P0 Urgent, P1 High, P2 Medium, P3 Low.

## Merging duplicates

1. Keep the issue that has the design or the owner.
2. Mark the others `duplicate` of it. Linear moves them to Duplicate and notifies their owners.
3. Move their blocking links to the kept issue. Linear keeps one link per pair, so a new link
   replaces an old one.
4. Append a "Merged issues" section to the kept issue: each duplicate, what covers it, the gaps,
   and its acceptance criteria. Append; never rewrite the owner's text.
5. In docs, one line for the kept issue that names the duplicates, as LIG-11482 above.

## Writing to Linear docs

- The API replaces the whole doc. Re-read the live content right before writing, and build the
  new version from it.
- Change only Gabriel's parts. Diff everything else against the live copy; it must be identical.
- Ask Gabriel to close the doc first. An open editor can write its older copy back.
- Re-read about 20 seconds after writing.
- Save a local copy in the repo's preplanning folder under .experimental before the first edit of
  a session.
- Every doc needs a parent, and the CLI cannot create one under a team. Call the `documentCreate`
  mutation with the team ID through `linear api`.

## Ask first

- Any change to someone else's issue: assignee, priority, description. Name the owner when asking.
