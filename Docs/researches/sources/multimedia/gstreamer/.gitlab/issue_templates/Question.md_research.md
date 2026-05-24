# Research: sources/multimedia/gstreamer/.gitlab/issue_templates/Question.md

Source group: `group-023688-3000374be306`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/.gitlab/issue_templates/Default.md`

**Purpose**
- Default GitLab issue template for bug reports in the GStreamer repo.
- Forces reporters to provide structured diagnostics (expected vs observed behavior, setup, repro steps, reproducibility, screenshots, attempted solutions, related issues, extra logs).

**Important symbols / configuration**
- Markdown section headers define required reporting fields:
  - `Describe your issue`, `Expected Behavior`, `Observed Behavior`, `Setup`, `Steps to reproduce`, `How reproducible`, `Screenshots`, `Solutions tried`, `Related non-duplicate issues`, `Additional Information`.
- HTML comments (`<!-- ... -->`) act as inline instructions and moderation guidance.
- Setup checklist fields:
  - `Operating System`, `Device`, `GStreamer Version`, `Command line`.
- Embedded support-routing guidance points usage/app-dev questions to:
  - GStreamer Discourse
  - GStreamer Matrix room

**Dependencies**
- Depends on GitLab issue-template mechanics (`.gitlab/issue_templates/*.md`).
- Operationally depends on users following the prompts; no runtime/code dependency.

**Integration role**
- Sits in project governance/workflow layer, not product runtime.
- Improves triage quality and consistency across maintainers by standardizing incoming bug reports.
- Works alongside other templates (e.g., `Question.md`) to direct issue traffic.

**Risks**
- Users may ignore or delete prompts, reducing report quality.
- Mixed usage/support guidance inside bug template may still allow misfiled support questions.
- Manual “delete as appropriate” device field can lead to inconsistent formatting.

**Study notes**
- This file is primarily a process artifact: useful for understanding maintainer expectations and bug-triage input schema.
- If researching contributor workflow, treat these headings as the minimum diagnostic contract expected from reporters.

---

## FILE: `sources/multimedia/gstreamer/.gitlab/issue_templates/Question.md`

**Purpose**
- Minimal issue template that redirects usage/app-development questions away from GitLab issues.

**Important symbols / configuration**
- Plain text only; no form fields.
- Contains two support channels:
  - Discourse (`https://discourse.gstreamer.org`)
  - Matrix room (`https://matrix.to/#/#gstreamer:gstreamer.org`)

**Dependencies**
- Depends on GitLab template selection behavior.
- Social/process dependency on users choosing the right channel.

**Integration role**
- Acts as a guardrail to keep issue tracker focused on actionable bugs/features.
- Complements `Default.md` by separating support traffic from engineering issue traffic.

**Risks**
- Very short template may not capture context before redirecting, making moderation follow-up necessary.
- Users may still post technical issues as “questions” if template choice is unclear.

**Study notes**
- Indicates an intentional repo policy: support and usage Q&A are externalized to community channels, while issue tracker is reserved for development workflow.

