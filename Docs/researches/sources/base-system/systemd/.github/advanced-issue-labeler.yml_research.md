# Research: sources/base-system/systemd/.github/advanced-issue-labeler.yml

Source group: `group-008406-2e0436ef7613`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/.github/FUNDING.yml`
- **Purpose:** Declares project funding metadata for GitHub’s sponsor UI.
- **Important symbols/config:** `custom` points to `https://spi-inc.org/projects/systemd/` (Software in the Public Interest project page).
- **Dependencies:** GitHub platform support for `FUNDING.yml`; no repo-internal code dependency.
- **Integration role:** Gives contributors a canonical donation path; complements governance/community files.
- **Risks:** Link rot or funding destination changes can leave stale donation guidance.
- **Study notes:** Minimal, single-key config; verify periodically that target org/project page is current.

### `sources/base-system/systemd/.github/advanced-issue-labeler.yml`
- **Purpose:** Auto-labels issues based on selected issue-template component values.
- **Important symbols/config:**  
  - `policy.template: [bug_report.yml, feature_request.yml]` scopes automation to those templates.  
  - `section.id: [component]` reads the component field.  
  - `block-list: [other]` excludes generic “other”.  
  - `label` map ties label names (`network`, `udev`, `pid1`, etc.) to keyword lists (CLI names, daemon names, subsystem terms).
- **Dependencies:** `redhat-plumbers-in-action/advanced-issue-labeler` syntax/engine; relies on matching template IDs and component option text.
- **Integration role:** Front-door triage accelerator; routes issues to subsystem maintainers via labels early.
- **Risks:** Drift between template component values and keyword keys can silently reduce labeling quality; ambiguous keys can mislabel.
- **Study notes:** Compare label taxonomy here with `.github/labeler.yml` to keep issue-label and PR-label vocab aligned.

### `sources/base-system/systemd/.github/dependabot.yml`
- **Purpose:** Configures automated dependency update PRs across CI/tooling ecosystems.
- **Important symbols/config:**  
  - `version: 2` (Dependabot schema).  
  - Update targets: `github-actions` at `/`, `pip` at `/.github/workflows`, `docker` at `/.clusterfuzzlite`.  
  - `schedule.interval: monthly` for all.  
  - `cooldown.default-days: 7` and `open-pull-requests-limit: 2` to throttle churn.  
  - `groups.actions.patterns: "*"` batches action updates.  
  - `ignore.dependency-name: systemd/mkosi` with explicit reproducibility rationale.
- **Dependencies:** GitHub Dependabot service; ecosystem manifests/workflow references in those directories.
- **Integration role:** Keeps CI and fuzzing infrastructure dependencies current while controlling noise.
- **Risks:** Monthly cadence may delay security fixes; pinned `mkosi` requires manual bump path (`tools/fetch-mkosi.py`) and can lag.
- **Study notes:** Good example of balancing reproducibility vs freshness; inspect whether security updates need faster cadence.

### `sources/base-system/systemd/.github/development-freeze.yml`
- **Purpose:** Enforces release-candidate development freeze policy messaging/label gating on PRs.
- **Important symbols/config:**  
  - `tags: ['^\\S*-rc\\d+$']` regex detects RC tags (e.g., `v253-rc1`).  
  - `labels.allow`: only `needs-stable-backport`, `dependencies`, `l10n 🌍` pass during freeze.  
  - `feedback.frozen-state` and `feedback.unfreeze-state` define automated maintainer-facing notices.
- **Dependencies:** `redhat-plumbers-in-action/devel-freezer` policy engine.
- **Integration role:** Process control for release hardening; reduces late feature/API risk near release.
- **Risks:** Regex/tagging conventions are critical; if release tagging changes, freeze may not trigger. Allowed-label list may become too strict/lenient over time.
- **Study notes:** Policy is repo-process metadata, not build/runtime behavior; verify compatibility with current release workflow conventions.

### `sources/base-system/systemd/.github/labeler.yml`
- **Purpose:** Auto-labels pull requests based on changed file paths/globs.
- **Important symbols/config:**  
  - `changed-files-labels-limit: 5` caps automatic label count per PR.  
  - Large label-to-glob mapping across subsystems (`network`, `udev`, `journal`, `sd-*`, `tests`, etc.).  
  - Uses `any-glob-to-any-file` patterns, including broad wildcards and targeted paths.
- **Dependencies:** GitHub labeler action/workflow consuming this schema; depends on stable repo layout and naming.
- **Integration role:** Scales PR triage by mapping touched code to maintainership areas, aiding review routing and filtering.
- **Risks:**  
  - Path drift/refactors can orphan rules.  
  - Broad globs can over-label noisy PRs; cap of 5 may hide additional relevant areas.  
  - Label taxonomy divergence versus issue-label policy can fragment triage semantics.
- **Study notes:** This file encodes subsystem boundaries in practice; useful artifact for architecture orientation and ownership heuristics.

