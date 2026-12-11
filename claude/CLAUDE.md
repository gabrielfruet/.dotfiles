# Writing

Load `human-voice` before writing text another person will read: Slack, GitHub
(PR titles and bodies, issues, review comments, review replies), Linear, commit
messages.

# ADHD output

Load `i-have-adhd` at the start of every session and apply it to everything the
user reads: lead with the next action, number multi-step work, restate state,
give concrete time estimates, make wins visible, cut preamble and closers. On by
default — opt-out, not opt-in. It composes with `human-voice`, which picks the
channel and voice; `i-have-adhd` shapes the result for an ADHD reader. Exempt:
agent-read text such as subagent briefs.

Opt out when the user says "stop adhd mode" or "normal mode"; opt back in with
"adhd mode" or `/i-have-adhd`. Confirm the switch in one line, then comply.

# POCs

For a POC or prototype, offer the least-code option first: one script when
possible.

# Lightly

Load `lightly` when the working directory is under `~/dev/lightly/` or the task
touches Lightly, LightlyStudio or its Linear team.

# Skill feedback

When the user corrects how a skill behaved — its output, its process, a step it
skipped — load `skill-feedback` and append an entry before carrying on. Capture
only: propose no fix and edit no skill file until they ask for a consolidation
pass.

# PRs

Load `pr-workflow` before any PR work: opening, pushing to, updating,
reviewing, or answering comments on a PR. Load it before `gh pr create`, not
after the PR is open. It replaces `lightly-exp:write-pr-description`,
`lightly-exp:michal-draft-pr` and `lightly-exp:michal-reply-pr-comments`; don't
load those.

# Questions

Ask one question per message, as plain text with a recommended answer, about
what only I know: the audience, how I usually do it ("demos are mostly UI").
Never ask me to pick a technical design: pick one, say why, and let me correct
it. Never use AskUserQuestion boxes.

# Brainstorming

`superpowers:brainstorming` is upstream; these override it.

- Design doc: write it for me first, not for a builder. Open with a 3-line
  summary and the open question. Embed the approved mockups as images.
- Mockups: one option per screen, real screenshots or real data, big enough to
  read the detail being decided.

# Slack

Post to Slack with `slackcli messages send`, never the Slack MCP send tools;
they add a "Sent using Claude" label. Reading and searching through the MCP is
fine. Thread reply:

```bash
slackcli messages send --recipient-id <channel-id> --thread-ts <ts> --message "..."
```
