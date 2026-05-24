# Research: sources/virtualization-containers/buildah/.github/ISSUE_TEMPLATE/podman_build_bug_report.yaml

Source group: `group-027241-91f2c246a5ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/.github/ISSUE_TEMPLATE/buildah_bug_report.yaml`

- **Purpose**: Defines the structured GitHub Issue Form for Buildah bug reports, forcing reporters to provide reproducible diagnostics before triage.
- **Important symbols/config**
  - `name`, `description`, `labels: ["kind/bug", "triage-needed"]` set issue metadata.
  - `body` includes required fields: `description`, `reproducer`, `received_results`, `expected_results`, `buildah_version`, `buildah_info`, `storage_conf`, `upstream_latest`.
  - `render: yaml` for command outputs and `render: toml` for `storage.conf` improves readability in issue body.
- **Dependencies**
  - GitHub Issue Forms YAML schema (`type: markdown|textarea|dropdown`, `validations.required`).
  - External docs/URLs: Buildah releases and containers/storage `containers-storage.conf.5.md`.
  - Reporter-side tooling assumptions: `buildah`, `rpm` or `apt`.
- **Integration role**
  - Front-door quality gate for bug intake in the Buildah repo.
  - Standardizes the minimum data maintainers need for reproduction and environment diagnosis.
- **Risks**
  - Requires `storage.conf`; may block or frustrate reporters who cannot locate/share it.
  - Strong “update first” guidance may reduce duplicate issues, but some users may still submit stale-version reports.
- **Study notes**
  - Form is tuned for Linux package-manager environments; less explicit for non-Linux platforms.
  - Explicit upstream-version check is a deliberate triage load reducer.

## FILE: `sources/virtualization-containers/buildah/.github/ISSUE_TEMPLATE/config.yaml`

- **Purpose**: Configures global GitHub issue-template behavior and alternate support/reporting routes.
- **Important symbols/config**
  - `blank_issues_enabled: true` allows free-form issues outside templates.
  - `contact_links` routes users to:
    - Buildah Discussions for questions.
    - Podman issues for non-`podman build` Podman problems.
- **Dependencies**
  - GitHub issue template configuration keys (`blank_issues_enabled`, `contact_links`).
  - External destinations: Buildah Discussions and Podman issue tracker.
- **Integration role**
  - Complements form templates by steering users to correct channels and reducing misfiled issues.
- **Risks**
  - With blank issues enabled, reporters can bypass structured data collection, increasing triage variance.
  - Long `name` text in second contact link may render awkwardly in UI.
- **Study notes**
  - This file is policy-level routing; it controls issue entry behavior across all templates in this folder.

## FILE: `sources/virtualization-containers/buildah/.github/ISSUE_TEMPLATE/podman_build_bug_report.yaml`

- **Purpose**: Defines a dedicated issue form for `podman build` bugs handled in Buildah’s tracker.
- **Important symbols/config**
  - Metadata mirrors Buildah bug template: `labels: ["kind/bug", "triage-needed"]`.
  - Required diagnostics: `podman_version`, `podman_info`, `storage_conf`, `upstream_latest`, plus repro/result fields.
  - Podman-specific triage fields:
    - `podman_in_a_container` (Yes/No)
    - `privileged_rootless`
    - `installation_source` (distribution/Brew/Mac installer/Desktop)
  - Includes troubleshooting guidance link for rootless login-session pitfalls.
- **Dependencies**
  - GitHub Issue Forms schema.
  - External docs/URLs: Podman releases, Podman troubleshooting guide, containers/storage docs.
  - Reporter-side tooling assumptions: `podman`, `rpm` or `apt`.
- **Integration role**
  - Captures Buildah-relevant Podman build failures while filtering out general Podman issues (paired with `config.yaml` routing).
  - Collects execution-context signals that strongly affect Podman behavior (containerized use, rootless mode, install source).
- **Risks**
  - Optional `privileged_rootless` (no `required`) may leave a key diagnostic gap.
  - Minor quality issues: typos in option text (`installion`, `Offical`) can reduce perceived polish/searchability.
  - Same `storage_conf` requirement may be high-friction for some reporters.
- **Study notes**
  - Form design reflects known failure domains in Podman/Buildah ecosystems: rootless sessions, nested container runtime, and packaging source differences.

