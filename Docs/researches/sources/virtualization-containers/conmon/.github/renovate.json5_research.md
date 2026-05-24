# Research: sources/virtualization-containers/conmon/.github/renovate.json5

Source group: `group-028265-171b2b23e608`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/conmon/.github/renovate.json5`

**Purpose**
- Defines Renovate Bot behavior for the `conmon` repo: baseline policy via shared org defaults plus a small repo-specific override.
- Adds custom dependency extraction for a nonstandard file (`hack/github-actions-setup`) using regex-based parsing.

**Important symbols / configuration**
- `"$schema"`: points to Renovate schema for validation/tooling support.
- `"extends"`: inherits `github>containers/automation//renovate/defaults.json5` (centralized org policy).
- `"rebaseWhen": "behind-base-branch"`: allows Renovate branches to auto-rebase when base branch advances.
- `"customManagers"`:
  - `customType: "regex"` for custom dependency discovery.
  - `fileMatch: ["hack/github-actions-setup"]` scopes parsing to one file.
  - `matchStrings`: captures `datasource`, `depName`, and `currentValue` from a specific comment+assignment pattern.
  - `versioningTemplate: "semver"` enforces semver interpretation for extracted values.

**Dependencies**
- External Renovate service and schema/docs.
- Shared config in `containers/automation` repo (hard dependency for inherited defaults).
- Local file format contract in `hack/github-actions-setup` must match the regex capture shape.

**Integration role**
- Acts as repo automation control-plane for dependency update PRs.
- Bridges Renovate to custom script-managed versions (outside native package managers), ensuring those versions still receive automated updates.

**Risks**
- Regex fragility: small formatting changes in `hack/github-actions-setup` can silently stop updates.
- Upstream defaults drift: behavior can change when `containers/automation` defaults change.
- Semver assumption may be wrong for some datasource/version formats if that file ever includes non-semver values.
- Comment notes only `main` branch config is effective; edits on other branches may be misleading during review/testing.

**Study notes**
- Maintainers documented a validation workflow via `renovate-config-validator` container; this is the key safety check before commit.
- Useful follow-up: inspect `hack/github-actions-setup` to verify exact match coverage and whether multiple dependency lines are supported as intended.

