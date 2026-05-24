# Research: sources/multimedia/gstreamer/subprojects/gst-docs/markdown/contribute/index.md

Source group: `group-023937-3c2d9bd0383b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-docs/markdown/contribute/index.md`

### Purpose
Canonical contributor and maintainer workflow guide for GStreamer on freedesktop GitLab. It documents end-to-end issue reporting, MR submission/revision, coding/commit conventions, maintainer merge/backport flow, and CI/doc-specific expectations.

### Important Symbols / Configuration
- Platforms/process endpoints:
  - `gitlab.freedesktop.org/gstreamer`
  - bugs shortcut page, Matrix room, security center.
- Required env/debug knobs for bug reports:
  - `G_DEBUG=fatal_warnings`
  - `GST_DEBUG=*:6`
  - `GST_DEBUG_FILE=/tmp/dbg.log` (+ `xz -9` compression advice)
- Git/MR workflow commands and conventions:
  - fork remote: `git remote add $GITLAB_USERNAME ...`
  - amend/update: `git commit --amend`, `git push --force-with-lease`
  - dry run push: `git push -u --dry-run ...`
- Style/tooling requirements:
  - `gst-indent-1.0` (for `.c/.cpp`, explicitly not headers)
  - `pre-commit` installation and commit hooks
  - `git commit --no-verify` bypass noted, CI still enforces checks
  - helper script: `scripts/check-commits.py`
- Docs/since-tag pipeline controls:
  - gtk-doc `Since: 1.XX` format requirement
  - hotdoc build flow and local fast iteration commands
  - `GST_ENABLE_DOC_PRE_COMMIT_HOOK=1`
  - optional `GST_DOC_BUILDDIR`
- Maintainer merge/backport controls:
  - Marge bot (`gstreamer-merge-bot`)
  - labels: `Merge in X hours/days`, `Needs backport`, `Maybe backport`, `Enhancement`, `WIP:`.

### Dependencies
- External services: freedesktop GitLab, GitLab MR/label/discussion mechanics, Matrix, CI infrastructure.
- Toolchain/docs stack: git, Meson/Ninja, pre-commit, pip/pipx, hotdoc, gst-indent.
- Project policy dependencies: monorepo `main`-first development, automated rebase/merge bot, CI gates for style/docs/since markers.

### Integration Role
- Acts as process contract between contributors and maintainers.
- Connects contributor actions (issue quality, commit hygiene, MR updates) to automation (pre-commit, CI, Marge, backport scripts).
- Bridges code contribution with documentation quality gates (since tags, hotdoc checks), reducing maintainer triage/review overhead.

### Risks / Failure Modes
- Process drift risk: references to UI flows, labels, and bot behavior can become stale as GitLab/CI evolves.
- Contributor friction: account verification/fork permissions and force-push/rebase complexity can block newcomers.
- Inconsistency risk: mixed guidance around rebasing timing may be misapplied by contributors.
- Tooling brittleness: local hook/doc build steps rely on specific environment/tool availability; failures can be hard to diagnose.

### Study Notes
- Treat this file as policy + operational runbook, not just onboarding prose.
- High-signal areas to memorize:
  - issue/MR naming prefixes (`element-name:`, `plugin-name:`, `lib:`),
  - commit message structure and “no Signed-off-by” rule,
  - MR update model (amend + force-with-lease, do not open replacement MRs),
  - Marge-trigger semantics and pipeline edge case with `Part-of` footers,
  - backport labeling model (`main` first, label-driven stable backports).

