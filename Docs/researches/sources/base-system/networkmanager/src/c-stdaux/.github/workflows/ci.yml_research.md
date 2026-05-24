# Research: sources/base-system/networkmanager/src/c-stdaux/.github/workflows/ci.yml

Source group: `group-003929-73b51ed80e4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/c-stdaux/.github/workflows/ci.yml`

### Purpose
Defines repository CI orchestration for `c-stdaux` via GitHub Actions, triggering validation on code changes (`push`, `pull_request`) and a daily scheduled run.

### Important symbols/configuration
- Workflow name: `Continuous Integration`.
- Triggers:
  - `push`
  - `pull_request`
  - `schedule` with cron `0 0 * * *` (daily at 00:00 UTC).
- Jobs (all reuse external workflows):
  - `ci-linux` (`Linux CI`): uses `bus1/cabuild/.github/workflows/ci-c-util.yml@v1` with:
    - `cabuild_ref: "v1"`
    - `linux: true`
    - `m32: true`
    - `matrixmode: true`
    - `valgrind: true`
  - `ci-macos` (`MacOS CI`): same reusable workflow with `macos: true`, `linux: false`.
  - `ci-windows` (`Windows CI`): same reusable workflow with `windows: true`, `linux: false`.
  - `ci-docs` (`Documentation CI`): uses `bus1/cabuild/.github/workflows/ci-sphinx.yml@v1` with `source: "./src/docs"`.

### Dependencies
- Hard dependency on external reusable workflows in `bus1/cabuild` at ref `v1`.
- Assumes Sphinx docs exist at `./src/docs`.
- Relies on GitHub Actions reusable workflow support and compatibility of passed inputs.

### Integration role
Acts as a thin top-level CI dispatcher: platform-specific build/test behavior is delegated to centralized `cabuild` workflows, keeping this repo’s CI config minimal and standardized.

### Risks
- Upstream dependency risk: behavior changes or outages in `bus1/cabuild@v1` impact CI here.
- Limited local visibility: core test/build steps are not defined inline, reducing immediate auditability.
- Schedule timing ambiguity for teams: cron runs in UTC, which may differ from maintainer local time expectations.
- Potential input drift if upstream reusable workflow input schema changes.

### Study notes
- To understand actual test/build steps, inspect:
  - `bus1/cabuild/.github/workflows/ci-c-util.yml@v1`
  - `bus1/cabuild/.github/workflows/ci-sphinx.yml@v1`
- Confirm whether `v1` is a moving tag or pinned immutable ref; this affects reproducibility and supply-chain stability.

