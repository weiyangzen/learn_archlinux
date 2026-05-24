# Research: sources/base-system/file/.github/workflows/codeql.yml

Source group: `group-002050-a5309b913b7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.github/workflows/codeql.yml`

### Purpose
Defines a GitHub Actions CodeQL advanced scanning workflow to run static security/code-quality analysis on this repository for selected languages (`c-cpp`, `python`) on pushes, PRs, and a weekly schedule.

### Important Symbols / Configuration
- `name: "CodeQL Advanced"`: identifies workflow in Actions UI.
- Triggers:
  - `push` on `master`
  - `pull_request` on `master`
  - `schedule` cron `20 4 * * 6` (weekly, Saturday 04:20 UTC)
- Job `analyze`:
  - Matrix-driven per language:
    - `c-cpp` with `build-mode: autobuild`
    - `python` with `build-mode: none`
  - Runner selection:
    - Swift would use `macos-latest`; all current matrix entries use `ubuntu-latest`.
- Permissions:
  - `security-events: write` (required for uploading code scanning results)
  - `packages: read`, `actions: read`, `contents: read`
- Core steps:
  1. `actions/checkout@v4`
  2. `github/codeql-action/init@v3` with `languages` and `build-mode` from matrix
  3. Optional manual build guard step (`if: matrix.build-mode == 'manual'`) intentionally fails until replaced
  4. `github/codeql-action/analyze@v3` with category `/language:${{matrix.language}}`

### Dependencies
- GitHub Actions runtime and hosted runners.
- Marketplace actions:
  - `actions/checkout@v4`
  - `github/codeql-action/init@v3`
  - `github/codeql-action/analyze@v3`
- Repository must contain analyzable source for configured languages and compatible build tooling for compiled-language autobuild/manual paths.

### Integration Role
- Security pipeline component for GitHub code scanning.
- Produces language-scoped SARIF findings tied to PRs/commits and scheduled background scans.
- Acts as a baseline, mostly template-driven setup with optional expansion (custom queries/manual build).

### Risks / Gaps
- Branch targeting is only `master`; repos using `main` won’t scan by default.
- `c-cpp` `autobuild` can fail on nonstandard build systems; fallback manual mode is not implemented.
- Language matrix may drift from actual repo contents (false sense of coverage).
- Weekly schedule only once; may be sparse for fast-moving security posture.
- No pinned SHA for actions (uses version tags), which is common but less strict supply-chain hardening.

### Study Notes
- This is a near-default GitHub CodeQL advanced template with minimal customization.
- Key maintenance task is keeping `matrix.include` aligned with real languages and ensuring compiled-language builds are reproducible in CI.
- If manual build is introduced, replace the guard step with concrete build commands and keep them deterministic for stable analysis quality.

