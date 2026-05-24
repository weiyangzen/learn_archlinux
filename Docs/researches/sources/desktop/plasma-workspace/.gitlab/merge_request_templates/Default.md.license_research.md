# Research: sources/desktop/plasma-workspace/.gitlab/merge_request_templates/Default.md.license

Source group: `group-012405-66bed20a04d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/.gitlab/merge_request_templates/Default.md`

**Purpose**
- Default GitLab merge request template for `plasma-workspace`.
- Standardizes contributor-provided context for review: rationale, testing, visuals, and bug linkage.

**Important Symbols / Configuration**
- `%{all_commits}`: GitLab template variable that expands to original commit messages.
- Fixed section headers:
  - `### Original commit message(s)`
  - `### Reason for the change`
  - `### Test plan`
  - `### Screenshots or screen recordings`
  - `### Bugs fixed`
- Embedded process conventions:
  - Commit-message guidance link (`cbea.ms/git-commit/#seven-rules`).
  - Bug reference keyword format: `BUG: [number]`.
  - Suggested before/after Markdown table for visual changes.

**Dependencies**
- GitLab merge request template mechanism (`.gitlab/merge_request_templates` path + variable expansion).
- KDE Bugzilla workflow via `BUG:` token convention.
- Human reviewer/contributor discipline (template is guidance, not enforcement).

**Integration Role**
- Sits in repository metadata/tooling, not runtime code.
- Improves review quality and traceability by making change intent, verification, and issue linkage explicit.

**Risks**
- Non-enforced fields may be left blank or low quality.
- Contributors may omit tests/screenshots despite prompts.
- `BUG:` usage consistency depends on manual compliance.

**Study Notes**
- This file is process infrastructure; changes here affect contribution/review ergonomics across the repo.
- Useful to inspect alongside CI/review policies to see what is enforced vs. suggested.

---

## FILE: `sources/desktop/plasma-workspace/.gitlab/merge_request_templates/Default.md.license`

**Purpose**
- License metadata sidecar for the MR template file.

**Important Symbols / Configuration**
- `SPDX-License-Identifier: GPL-2.0-or-later`
- `SPDX-FileCopyrightText: 2024 Nate Graham <nate@kde.org>`

**Dependencies**
- SPDX tooling and repository license-scanning/compliance workflows.

**Integration Role**
- Provides machine-readable legal attribution for non-code documentation/template content.
- Supports KDE/repo-wide licensing consistency and automated checks.

**Risks**
- If out of sync with file ownership/license intent, can create compliance ambiguity.
- Minimal functional risk; impact is legal/process-oriented.

**Study Notes**
- Sidecar `.license` files indicate explicit SPDX hygiene practices in this source tree.
- Worth checking whether all template/docs files follow the same licensing pattern.

