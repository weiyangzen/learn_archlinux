# Research: sources/input/librime/.github/ISSUE_TEMPLATE/feature-request.md

Source group: `group-022688-d490ce465c1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/librime/.github/ISSUE_TEMPLATE/bug-report.md`

**Purpose**
- Defines the GitHub Issue Form template for bug submissions.
- Standardizes incoming bug reports so maintainers get reproducible, actionable information.

**Important symbols / configuration**
- Front matter:
  - `name: Bug report`
  - `about: Create a report to help us improve`
  - `labels: bug`
- Required reporting structure includes:
  - Bug description
  - Reproduction steps
  - Expected behavior
  - Log
  - Screenshots
  - Flavor checklist (`ibus-rime`, `fcitx-rime`, `fcitx5-rime`, `Squirrel`, `Trime`, `Weasel`)
  - Package metadata (`OS`, `Version`, `URI`)
  - Additional context

**Dependencies**
- Depends on GitHub issue template/front-matter behavior.
- Operationally depends on reporters providing logs/package info.

**Integration role**
- Ties issue intake to Librime’s multi-frontend ecosystem by explicitly capturing “flavor” and package source details.
- Works with repo issue settings and labeling workflow.

**Risks**
- Flavor list can become stale if new frontends/distributions appear.
- Template fields are mostly guidance text, not strict validation; reports may still be incomplete.
- `URI`/version formatting may vary across reporters, reducing triage consistency.

**Study notes**
- Strong triage-oriented template: asks for reproducibility + environment provenance.
- Good signal for downstream packaging issues (not just core engine bugs).

---

### FILE: `sources/input/librime/.github/ISSUE_TEMPLATE/config.yml`

**Purpose**
- Configures global issue-template behavior.

**Important symbols / configuration**
- `blank_issues_enabled: false` disables free-form blank issues.

**Dependencies**
- GitHub issue template configuration system.

**Integration role**
- Forces users through defined templates (bug/feature), improving structured intake quality.

**Risks**
- Can frustrate edge-case reporters if templates don’t fit their scenario.
- Requires templates to stay comprehensive; otherwise users may misfile.

**Study notes**
- Governance choice prioritizes consistency over flexibility.

---

### FILE: `sources/input/librime/.github/ISSUE_TEMPLATE/feature-request.md`

**Purpose**
- Defines the GitHub template for enhancement/feature suggestions.

**Important symbols / configuration**
- Front matter:
  - `name: Feature request`
  - `about: Suggest an idea for this project`
  - `labels: enhancement`
- Prompt structure:
  - Problem statement
  - Desired solution
  - Alternatives considered
  - Additional context/screenshots

**Dependencies**
- GitHub issue template/front-matter handling.
- Reporter ability to articulate use case and alternatives.

**Integration role**
- Channels ideation into comparable, reviewable proposals.
- Pre-labeling (`enhancement`) supports backlog filtering/prioritization.

**Risks**
- No explicit fields for scope/compatibility/impact, so feasibility context may be missing.
- Template encourages narrative quality but cannot enforce technical depth.

**Study notes**
- Lightweight but effective product-feedback intake; complements stricter bug template.

