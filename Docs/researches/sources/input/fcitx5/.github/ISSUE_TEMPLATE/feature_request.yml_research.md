# Research: sources/input/fcitx5/.github/ISSUE_TEMPLATE/feature_request.yml

Source group: `group-022537-f2628388542d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/.github/ISSUE_TEMPLATE/bug_report.yml`

**Purpose**
Defines the GitHub Issue Form used for bug reports, structured to collect reproducible and diagnosable information.

**Important symbols / configuration**
- `name: Bug Report`, `description`: form metadata shown in GitHub UI.
- `body` fields:
  - `summary`: free-text bug overview; explicitly allows Chinese.
  - `step_to_reproduce`: required; includes a guided placeholder sequence.
  - `expected_behavior`: required.
  - `diagnose`: required; asks for `LANGUAGE=en fcitx5-diagnose` output and app-running context.
- `validations.required: true` on key diagnostic sections enforces minimum report completeness.

**Dependencies**
- GitHub Issue Forms YAML schema (`type: textarea`, `attributes`, `validations`).
- External runtime tool expectation: `fcitx5-diagnose` command availability for reporters.

**Integration role**
Acts as triage input normalization for maintainers: reproducibility steps + expected behavior + standardized diagnostic output.

**Risks**
- No mandatory environment metadata fields (OS/version/fcitx5 version) may still leave gaps.
- Free-form text can vary in quality despite required fields.
- If users cannot run `fcitx5-diagnose`, required validation may block submission.

**Study notes**
- Strong emphasis on actionable debugging data.
- Bilingual note suggests project expects multilingual community reports.

---

## FILE: `sources/input/fcitx5/.github/ISSUE_TEMPLATE/config.yml`

**Purpose**
Configures repository issue-creation behavior and directs non-bug traffic to discussion/support channels.

**Important symbols / configuration**
- `blank_issues_enabled: false`: prevents unstructured issue submissions.
- `contact_links`: curated alternatives:
  - GitHub Discussions
  - Telegram group
  - Wiki
  - Release site
  - Android repo
  - Mac OS repo

**Dependencies**
- GitHub repository issue template config schema.
- External URLs and target repos/sites must remain valid.

**Integration role**
Governance layer for issue intake: forces template-based issues and routes questions/platform-specific topics away from tracker.

**Risks**
- `https://github.com/fcitx/fcitx5/dicussions` appears misspelled (`dicussions`), likely a broken Discussions link.
- External links can rot or move, degrading support routing quality.

**Study notes**
- Shows intentional separation between bug tracker and community/support channels.
- Includes ecosystem pointers beyond core repo (Android/macOS).

---

## FILE: `sources/input/fcitx5/.github/ISSUE_TEMPLATE/feature_request.yml`

**Purpose**
Defines a minimal GitHub Issue Form for feature requests.

**Important symbols / configuration**
- `name: Feature Request`, `description`.
- Single required field:
  - `summary` (`textarea`) with `validations.required: true`.

**Dependencies**
- GitHub Issue Forms YAML schema.

**Integration role**
Provides lightweight structured intake for enhancement ideas while maintaining template consistency.

**Risks**
- Very minimal schema may under-specify requests (no use case, motivation, alternatives, scope fields), increasing maintainer follow-up burden.

**Study notes**
- Compared to bug form, this is intentionally low-friction but less information-rich.

