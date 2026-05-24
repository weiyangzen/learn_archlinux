# Research: sources/base-system/coreutils/.github/PULL_REQUEST_TEMPLATE.txt

Source group: `group-001141-6b7c8889a761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/coreutils/.github/ISSUE_TEMPLATE.txt`

**Purpose**
- Defines the project’s preferred bug/suggestion intake path for Coreutils: email lists, not GitHub Issues as primary channel.
- Redirects reporters to self-service docs before filing to reduce noise.

**Important symbols / configuration**
- Contact endpoints: `coreutils@gnu.org` (suggestions), `bug-coreutils@gnu.org` (bugs).
- Pre-report references:
  - Coreutils FAQ
  - Coreutils Gotchas
- Includes GPLv3+ license header comment block (FSF copyright 2017–2026).

**Dependencies**
- Operational dependency on GNU mailing list workflow.
- Documentation dependency on external URLs remaining valid.

**Integration role**
- Sits in `.github` to shape contributor behavior at issue-creation time on GitHub mirrors/forks.
- Acts as process guardrail: encourages triage/read-first culture before maintainers receive reports.

**Risks**
- Users may ignore template text and still open GitHub issues.
- External links can drift or go stale.
- “Email-first” process may be unfamiliar to GitHub-native contributors, lowering report quality or participation.

**Study notes**
- This file is governance/process metadata, not build/runtime logic.
- It reflects GNU project norms: mailing-list-driven maintenance and pre-report due diligence.

---

### FILE: `sources/base-system/coreutils/.github/PULL_REQUEST_TEMPLATE.txt`

**Purpose**
- Defines preferred contribution path for code changes: email patches rather than GitHub PR flow.
- Sets contributor expectations on prep docs and legal requirements.

**Important symbols / configuration**
- Contact endpoints: `coreutils@gnu.org`, `bug-coreutils@gnu.org`.
- Required contributor docs:
  - `HACKING`
  - `README-hacking`
- Policy links:
  - Rejected feature requests list
  - FSF copyright-assignment rationale
- Workflow hint: generate patches with `git format-patch`.
- Threshold rule: significant changes (about `> ~10` lines) require FSF assignment.
- Includes GPLv3+ license header comment block.

**Dependencies**
- Depends on Savannah-hosted Coreutils docs and GNU legal/process pages.
- Depends on maintainers processing patch emails and assignment workflow.

**Integration role**
- Repository-level contributor onboarding and policy enforcement surface.
- Bridges GitHub entrypoint to canonical GNU development process (mailing list + patch attachments).

**Risks**
- Contributors used to PR-based review may miss/skip email workflow.
- “~10 lines” significance heuristic can be interpreted inconsistently.
- Legal assignment requirement can slow first-time contributions.

**Study notes**
- This template is procedural infrastructure: contribution channeling, not technical implementation.
- It encodes both technical submission format (`git format-patch`) and governance constraints (copyright assignment).

