# Research: sources/virtualization-containers/skopeo/systemtest/tmt/main.fmf

Source group: `group-037227-dc7747612818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/systemtest/tmt/main.fmf`

### Purpose
Defines a TMT system-test entry for Skopeo that validates required RPMs and then runs repository-local system tests via `make`.

### Important symbols / configuration
- `environment.SKOPEO_BINARY: /usr/bin/skopeo`
  - Pins the binary path used by tests.
- `adjust`
  - Conditional override: when `initiator != "packit"`, sets `RELEASE_TESTING: true`.
  - Indicates behavior differs between Packit-triggered runs and other initiators.
- `summary: System test`
  - Human-readable test label.
- `test` script:
  - `rpm -q containers-common skopeo-tests` checks required packages are installed.
  - `make -C $(git rev-parse --show-toplevel) test-system-local` runs system tests from repo root.
- `require`
  - Declares runtime prerequisites: `git-core`, `make`, `skopeo-tests`.
- `duration: 60m`
  - Expected/allowed execution window.

### Dependencies
- OS packages: `containers-common`, `skopeo-tests`, plus required tools `git-core`, `make`.
- Git repository context is required (`git rev-parse --show-toplevel`).
- Make target dependency: `test-system-local` must exist at repo top-level Makefile.

### Integration role
Acts as the TMT orchestration glue between package/environment validation and the project’s Make-based system-test target. It ensures tests can run both in Packit and non-Packit initiator contexts with slight environment adjustments.

### Risks / fragility
- Hardcoded `SKOPEO_BINARY` may fail on nonstandard install paths.
- Test execution assumes a valid Git checkout; archive-only or detached contexts may break `git rev-parse`.
- Package name assumptions (`skopeo-tests`, `containers-common`) can be distro/version sensitive.
- 60-minute duration may be insufficient under slow CI or overloaded environments.

### Study notes
- Confirm where `RELEASE_TESTING` is consumed and how behavior differs for Packit vs others.
- Inspect the `test-system-local` target to understand actual system-test coverage and side effects.
- Verify whether TMT `require` and explicit `rpm -q` are intentionally redundant (early fail vs dependency declaration).

