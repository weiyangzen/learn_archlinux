# Research: sources/virtualization-containers/podman/.github/ISSUE_TEMPLATE/feature_request.yaml

Source group: `group-034556-82d74bcc4449`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/.github/ISSUE_TEMPLATE/bug_report.yaml`

**Purpose**
- Defines the structured GitHub Issue Form for Podman bug reports.
- Forces reporters to provide reproducibility and environment diagnostics before triage.

**Important symbols/configuration**
- Top-level metadata: `name: Bug Report`, `description`, default labels `["kind/bug", "triage-needed"]`.
- `body` mixes:
  - `markdown` guidance with links to `ISSUE.md`, `SUPPORT.md`, `troubleshooting.md`, and version-check instructions.
  - Required `textarea` fields: `description`, `reproducer`, `received_results`, `expected_results`, `podman_info`.
  - `dropdown` fields: `podman_in_a_container`, `privileged_rootless`, `upstream_latest`.
  - Optional context fields: `additional_environment`, `additional_info`.
- `podman_info` uses `render: yaml` to improve readability of diagnostic output.

**Dependencies**
- GitHub Issue Forms YAML schema (`type`, `attributes`, `validations`).
- External Podman docs and release pages referenced by URL.
- Runtime diagnostic commands (`podman version`, `podman info`, `rpm -q podman`, macOS commands) expected from reporters.

**Integration role**
- Front door for bug intake in the repo; normalizes issue quality and triage metadata.
- Encourages self-service (upgrade/troubleshooting checks) to reduce duplicate or stale bug reports.

**Risks**
- Guidance-heavy form may increase drop-off for casual reporters.
- Links to docs are hardcoded; drift or moved docs can degrade instructions.
- `privileged_rootless` is not required, so privilege context may be missing in some reports.

**Study notes**
- Good example of pre-triage enforcement through required fields plus diagnostic command prompts.
- Labeling strategy (`kind/bug`, `triage-needed`) indicates workflow coupling with triage automation/process.

---

### FILE: `sources/virtualization-containers/podman/.github/ISSUE_TEMPLATE/config.yml`

**Purpose**
- Configures global behavior for GitHub issue templates in the Podman repo.

**Important symbols/configuration**
- `blank_issues_enabled: true`: allows opening free-form issues outside templates.
- `contact_links`:
  - Redirects Podman Desktop issues to `containers/podman-desktop`.
  - Directs questions to GitHub Discussions instead of Issues.

**Dependencies**
- GitHub issue template config semantics.
- External endpoints for Podman Desktop issues and Discussions.

**Integration role**
- Routing layer for issue intake; reduces misfiled issues and support noise in core issue tracker.
- Complements template files by providing alternative channels.

**Risks**
- Allowing blank issues can bypass structured fields and reduce report quality.
- If contact links change, misrouting can reappear.

**Study notes**
- This file is governance-oriented rather than form-oriented; it shapes contributor flow before template selection.

---

### FILE: `sources/virtualization-containers/podman/.github/ISSUE_TEMPLATE/feature_request.yaml`

**Purpose**
- Defines the structured GitHub Issue Form for feature requests.

**Important symbols/configuration**
- Metadata: `name: Feature Request`, default label `["kind/feature"]`.
- Form fields:
  - Required: `feature_description`.
  - Optional: `potential_solution`, `alternatives`, `additional_context`.
- Uses concise prompt-first UX with minimal friction compared to bug form.

**Dependencies**
- GitHub Issue Forms YAML schema.
- Maintainer workflow that relies on `kind/feature` labeling for backlog triage.

**Integration role**
- Standardizes feature intake while keeping barrier low for ideation.
- Separates feature discussions from bug reports via label taxonomy and dedicated template.

**Risks**
- Only one required field may produce underspecified requests.
- No explicit prioritization/use-case impact field, which may increase follow-up load on maintainers.

**Study notes**
- Deliberate contrast with bug template: lightweight collection for exploratory proposals vs. high-rigor diagnostic bug intake.

