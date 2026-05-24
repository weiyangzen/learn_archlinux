# Research: sources/virtualization-containers/runc/.github/ISSUE_TEMPLATE/bug_report.yaml

Source group: `group-037021-f4d7f559b5a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/.github/ISSUE_TEMPLATE/bug_report.yaml`

**Purpose**
- Defines the GitHub Issue Form for bug reports in `opencontainers/runc`.
- Standardizes incoming bug data so maintainers get reproducible diagnostics and version/environment context.

**Important symbols / configuration**
- `name: Bug report`, `description`: user-facing template metadata.
- `labels: kind/unconfirmed-bug-claim`: auto-labels new bug submissions as unconfirmed.
- `body`: structured form blocks:
  - Intro markdown with duplicate-check guidance.
  - Security-reporting warning pointing to `opencontainers/.github/SECURITY.md` (no public issue/PR for security bugs).
  - Required fields:
    - `Description`
    - `Describe the results you received and expected`
    - `What version of runc are you using?`
  - Repro guidance field with scripted step skeleton (`1. 2. 3.`).
  - Optional host diagnostics placeholders (`/etc/os-release`, `uname -a`).

**Dependencies**
- GitHub Issue Forms YAML schema (`type: markdown`, `type: textarea`, `validations.required`, etc.).
- External security policy URL in OCI org repo.
- runc CLI convention via placeholder `runc --version`.

**Integration role**
- Part of repo-level triage workflow under `.github/ISSUE_TEMPLATE`.
- Works with GitHub issue labeling and maintainer triage queues; pushes users away from security disclosure through issues.

**Risks / limitations**
- `blank_issues_enabled` is controlled elsewhere and currently true (see `config.yml`), so users can bypass the form.
- Label `kind/unconfirmed-bug-claim` assumes downstream automation or manual triage exists; otherwise label noise can accumulate.
- Security guidance relies on users reading intro text; no hard enforcement in template alone.

**Study notes**
- Fork provenance comment indicates template drift risk vs upstream (`containerd/nerdctl`); periodic sync checks may matter.
- Good reproducibility emphasis: explicit script-like steps request reduces ambiguous bug reports.

---

### FILE: `sources/virtualization-containers/runc/.github/ISSUE_TEMPLATE/config.yml`

**Purpose**
- Configures global behavior for GitHub issue creation UX in the runc repo.

**Important symbols / configuration**
- `blank_issues_enabled: true`: allows free-form issues in addition to templates.
- `contact_links`: redirects non-bug traffic:
  - GitHub Discussions (explicit “ask a question” path).
  - OCI Slack invite.
  - OCI dev mailing list.
- Includes required `about` text for each contact link (notably Slack has minimal placeholder due GitHub requirement).

**Dependencies**
- GitHub Issue Template config schema.
- External community endpoints:
  - Discussions URL in `opencontainers/runc`
  - CommunityInviter Slack join link
  - Google Groups mailing list URL

**Integration role**
- Complements specific templates by steering users to appropriate support channels.
- Reduces misuse of bug tracker for Q&A by presenting alternatives at issue-creation time.

**Risks / limitations**
- Allowing blank issues can weaken data quality and bypass required bug fields.
- External links can expire or change ownership; periodic validation needed.
- Minimal Slack `about` text may be less informative than other contact options.

**Study notes**
- The messaging is intentionally preventive: asks uncertain users to start in Discussions first, which can reduce false bug filings.
- Fork provenance comment suggests this config may track upstream patterns but can diverge over time.

