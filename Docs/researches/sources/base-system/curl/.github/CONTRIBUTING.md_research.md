# Research: sources/base-system/curl/.github/CONTRIBUTING.md

Source group: `group-001307-1ba2d688955e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/.github/CODEOWNERS`
- **Purpose:** Placeholder for GitHub CODEOWNERS; currently contains only license header.
- **Important symbols/config:** No ownership rules are defined.
- **Dependencies:** GitHub CODEOWNERS mechanism (inactive here due to no patterns).
- **Integration role:** Does not currently influence reviewer auto-assignment or ownership enforcement.
- **Risks:** Missing ownership mapping can reduce review routing quality and accountability.
- **Study notes:** Treat as intentionally empty or incomplete; check whether ownership is managed elsewhere.

### `sources/base-system/curl/.github/CONTRIBUTING.md`
- **Purpose:** Lightweight contributor entrypoint for curl.
- **Important symbols/config:** Directs readers to watch repo, join mailing lists, read `/docs/CONTRIBUTE.md`, and submit via mailing list/PR/issue.
- **Dependencies:** External link to `https://curl.se/mail/`; internal dependency on `/docs/CONTRIBUTE.md`.
- **Integration role:** GitHub-facing onboarding document that funnels contributors to canonical contribution policy.
- **Risks:** High-level only; if `/docs/CONTRIBUTE.md` changes or moves, this file can become misleading.
- **Study notes:** Real process details are intentionally delegated; primary policy source is not this file.

### `sources/base-system/curl/.github/FUNDING.yml`
- **Purpose:** Configures GitHub sponsorship/funding links.
- **Important symbols/config:** `github: curl`, `open_collective: curl`.
- **Dependencies:** GitHub funding UI + Open Collective profile.
- **Integration role:** Enables “Sponsor” surfaces in repository UI.
- **Risks:** Low technical risk; only stale if organization handles or slugs change.
- **Study notes:** Pure metadata; no CI/runtime impact.

### `sources/base-system/curl/.github/dependabot.yml`
- **Purpose:** Automates dependency update PRs.
- **Important symbols/config:**
  - `version: 2`
  - Ecosystems: `github-actions` (root, monthly), `pip` (`.github/scripts`, `tests`, monthly).
  - Cooldowns: default 7 days; pip has semver-specific delays (major 15, minor 7, patch 3).
  - Grouping: all dependencies grouped (`patterns: '*'`) per ecosystem.
  - Commit prefix: `GHA:`.
- **Dependencies:** GitHub Dependabot service; manifest files under configured directories.
- **Integration role:** Keeps CI actions and Python test/tooling dependencies current with reduced PR noise (grouping + cooldown).
- **Risks:** Monthly cadence can delay urgent fixes; broad grouping can hide problematic single-package upgrades.
- **Study notes:** Notably uses `directories` for pip across two paths; reviewers should inspect grouped PR scope carefully.

### `sources/base-system/curl/.github/labeler.yml`
- **Purpose:** Auto-labels PRs by changed paths to assist triage.
- **Important symbols/config:**
  - Extensive label taxonomy (protocols/features/platforms, e.g., `HTTP/3`, `TLS`, `Windows`, `tests`, `documentation`).
  - Uses `any-glob-to-all-files` for “topic-pure” PRs and `any-glob-to-any-file` for additive tags.
  - Includes documented caveat: `any-glob-to-all-files` behaves like one-glob-to-all-files; braces/comma workaround used.
  - Contains negative glob filtering under `documentation` to avoid build-file mislabeling.
- **Dependencies:** `.github/workflows/label.yml` + `actions/labeler` behavior and glob semantics.
- **Integration role:** First-pass metadata enrichment for maintainers; supports sorting/routing without replacing human triage.
- **Risks:** Glob complexity can produce false positives/negatives; semantic misunderstanding of matcher behavior is a known footgun.
- **Study notes:** This file encodes project subsystem boundaries; useful as a map of curl’s architectural/topic areas.

### `sources/base-system/curl/.github/lock.yml`
- **Purpose:** Auto-locks inactive closed threads.
- **Important symbols/config:** `daysUntilLock: 90`, `lockComment: false`, optional scope filter commented out.
- **Dependencies:** `dessant/lock-threads` action/app.
- **Integration role:** Repository hygiene to reduce necroposting on closed issues/PRs.
- **Risks:** With no pre-lock comment, users get less context when lock occurs; can feel abrupt.
- **Study notes:** Currently applies broadly unless action-side defaults are narrowed.

### `sources/base-system/curl/.github/stale.yml`
- **Purpose:** Marks/auto-closes inactive issues.
- **Important symbols/config:**
  - `daysUntilStale: 180`, `daysUntilClose: 14`
  - `exemptLabels`: `pinned`, `security`
  - `staleLabel: stale`
  - Custom stale warning message; `closeComment: false`.
- **Dependencies:** Stale bot/action consuming this schema.
- **Integration role:** Issue backlog lifecycle management with explicit inactivity windows.
- **Risks:** Legitimate long-lived issues may close if not labeled/exempted; no close comment reduces closure transparency.
- **Study notes:** Security and pinned are protected; maintainers should label strategic issues early to avoid accidental churn.

