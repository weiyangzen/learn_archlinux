# Research: sources/desktop/xdg-desktop-portal/.github/ISSUE_TEMPLATE/bug-report.yml

Source group: `group-017741-9e26fb74be47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/xdg-desktop-portal/.github/ISSUE_TEMPLATE/bug-report.yml`

**Purpose**
- Defines a structured GitHub issue form for bug/crash reports, forcing reporters to provide environment, version, behavior, and reproduction details.

**Important symbols / configuration**
- Top-level metadata:
  - `name: Bug Report`
  - `description: Report a bug or crash`
  - `labels: bug,`
- Required fields:
  - `distribution` (OS/distro)
  - `version` (dropdown: `1.21`, `1.20`, `1.18`, `Git`, `Other`)
  - `desktop_environment` (predefined DE list + `Other`)
  - `expected_behavior`, `current_behavior`, `steps_to_reproduce`
- Optional companion “Other” fields:
  - `version_other`
  - `desktop_environment_other`
- Repro steps textarea includes placeholder and default numbered scaffold.

**Dependencies**
- Relies on GitHub Issue Forms YAML schema (`type`, `id`, `attributes`, `validations`).
- Depends on GitHub repository issue template loading under `.github/ISSUE_TEMPLATE/`.

**Integration role**
- Front door for bug intake quality: standardizes triage input and reduces back-and-forth.
- Works alongside template config (`config.yml`) that disables blank issues.

**Risks / gaps**
- `labels: bug,` may be interpreted as literal label text including comma (`bug,`) instead of `bug` depending on parser behavior.
- Version list is manually curated and can become stale quickly.
- “Other” follow-up fields are optional even when `Other` is selected, so reporters may still omit exact values.
- DE grouping (`Cinnamon / MATE / Xfce`) loses granularity for backend-specific issues.

**Study notes**
- Check GitHub Issue Forms docs for exact label parsing semantics here.
- Consider conditional required logic for `*_other` fields (if supported) or explicit instruction text to reduce incomplete reports.
- Consider adding fields often needed for portal bugs (backend implementation, Wayland/X11, app involved, logs).

---

## FILE: `sources/desktop/xdg-desktop-portal/.github/ISSUE_TEMPLATE/config.yml`

**Purpose**
- Controls issue template behavior at repo level and routes non-bug/support traffic to a support channel.

**Important symbols / configuration**
- `blank_issues_enabled: false`: blocks free-form issues, nudging users into templates.
- `contact_links` entry:
  - `name: Help/Support`
  - `url: https://matrix.to/#/#xdg-desktop-portals:matrix.org`
  - `about`: directs usage/config questions to Matrix instead of issue tracker.

**Dependencies**
- GitHub issue template config schema (`config.yml` under `.github/ISSUE_TEMPLATE/`).
- External dependency on Matrix room availability.

**Integration role**
- Complements `bug-report.yml` by enforcing structured reporting and deflecting support questions out of bug tracker.

**Risks / gaps**
- No alternative contact path if Matrix link is inaccessible for some users.
- With blank issues disabled, missing template types (feature request, regression, security guidance) can create filing friction.

**Study notes**
- Validate whether additional templates are needed for non-bug workflows.
- Periodically verify Matrix link health and moderation expectations for support routing.

