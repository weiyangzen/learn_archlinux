# Research: sources/base-system/systemd/.github/linters/actionlint.yml

Source group: `group-008408-73f618de8469`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/.github/linters/actionlint.yml`

### Purpose
Configures `actionlint` to recognize non-standard self-hosted GitHub runner labels used by this repository’s CI, so workflow linting does not flag valid `runs-on` values as errors.

### Important symbols / configuration
- `self-hosted-runner.labels`:
  - `ubuntu-24.04-ppc64le`
  - `ubuntu-24.04-ppc64le-p10`
  - `ubuntu-24.04-s390x`
- Inline note indicates these labels are IBM-provided runner variants, not default GitHub-hosted labels.

### Dependencies
- Depends on `actionlint` behavior for validating GitHub Actions workflow syntax and runner labels.
- Implicitly tied to workflow files that reference these labels in `runs-on`.

### Integration role
- Part of repository linting setup under `.github/linters`.
- Acts as compatibility glue between CI linting and actual infrastructure (custom architecture runners).

### Risks
- Label drift: if runner labels change in infrastructure but this file is not updated, lint may pass/fail inconsistently with real CI.
- Undercoverage: missing labels here can create false-positive lint errors.
- Overpermissive entries can hide typos if obsolete labels remain listed.

### Study notes
- When reviewing CI failures, compare this list with current `runs-on` usage across workflows.
- For new architectures or runner renames, update this file alongside workflow changes to keep linting authoritative.

