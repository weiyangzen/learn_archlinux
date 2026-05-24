# Research: sources/virtualization-containers/moby/.github/ISSUE_TEMPLATE/feature_request.yml

Source group: `group-032303-a0cfe7beff1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/.github/ISSUE_TEMPLATE/bug_report.yml`

**Purpose**
Defines the structured GitHub Issue Form for bug reports in Moby, forcing reporters to provide reproducible and environment-specific details.

**Important symbols / configuration**
- `name`, `description`: form metadata shown in issue picker.
- `labels`: auto-applies `kind/bug` and `status/0-triage` for workflow routing.
- `body`: multi-field schema with required sections:
  - `description` (required): bug summary.
  - `repro` (required): reproduction steps.
  - `expected`: expected behavior.
  - `version` (required, `render: bash`): `docker version` output template.
  - `info` (required, `render: bash`): `docker info` output template.
  - `additional`: optional logs/context.
- Opening markdown block explicitly redirects security issues to `security@docker.com`.

**Dependencies**
- GitHub Issue Forms YAML schema (`type`, `id`, `attributes`, `validations`, `render`).
- Repository label taxonomy (`kind/bug`, `status/0-triage`) must exist/align with triage automation.

**Integration role**
Acts as first-line triage normalization: ensures maintainers receive reproducible steps plus runtime/system metadata, reducing back-and-forth and improving issue classification quality.

**Risks**
- Required `docker info`/`docker version` may include sensitive environment details if users do not redact.
- Security bugs may still be filed publicly despite warning text.
- Placeholder versions can become stale, potentially confusing less experienced reporters.

**Study notes**
- Strong example of “high-friction but high-signal” bug intake.
- `render: bash` improves readability for diagnostics-heavy fields.
- Good pattern: security routing reminder duplicated in template body even with repo-level contact links.

---

### `sources/virtualization-containers/moby/.github/ISSUE_TEMPLATE/config.yml`

**Purpose**
Repository-level issue template behavior control: disables freeform issues and provides alternate contact paths.

**Important symbols / configuration**
- `blank_issues_enabled: false`: forces users through defined templates/forms.
- `contact_links`:
  - Security reporting link to `SECURITY.md`.
  - Discussions link for questions/topics outside bug/feature tracker scope.

**Dependencies**
- GitHub issue template configuration support.
- Valid destination URLs (`SECURITY.md`, Discussions endpoint).

**Integration role**
Complements per-template forms by controlling entry points; reduces misfiled issues and channels non-bug traffic away from issue tracker.

**Risks**
- If links become outdated, users may lose clear escalation/discussion paths.
- Disabling blank issues can block edge-case reports not fitting available templates.

**Study notes**
- Central policy file for issue intake governance.
- Works with template-level security messaging to enforce responsible disclosure patterns.

---

### `sources/virtualization-containers/moby/.github/ISSUE_TEMPLATE/feature_request.yml`

**Purpose**
Defines a minimal GitHub Issue Form for feature requests.

**Important symbols / configuration**
- `labels`: auto-applies `kind/feature` and `status/0-triage`.
- Single required `description` textarea asks for requested functionality.

**Dependencies**
- GitHub Issue Forms schema.
- Label taxonomy compatibility with project triage process.

**Integration role**
Separates enhancement intake from bug reports while still feeding same triage queue (`status/0-triage`), enabling consistent prioritization workflows.

**Risks**
- Very minimal schema may produce low-context requests (no use case, alternatives, impact fields).
- Could increase maintainer follow-up burden compared with richer feature templates.

**Study notes**
- Intentional low-friction design for idea capture.
- Candidate for future expansion (problem statement, motivation, acceptance criteria) if signal quality becomes an issue.

