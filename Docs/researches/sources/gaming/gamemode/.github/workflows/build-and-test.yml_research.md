# Research: sources/gaming/gamemode/.github/workflows/build-and-test.yml

Source group: `group-017838-c18392ae4953`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/gamemode/.github/workflows/build-and-test.yml`

### Purpose
Primary CI workflow for push/PR validation: enforces formatting, builds/installs, runs tests, runs a DBus-based simulation command, performs static analysis, and always uploads Meson logs for debugging.

### Important symbols / configuration
- Workflow name: `Build and test`
- Triggers: `on: [push, pull_request]`
- Permissions:
  - `contents: read`
  - `actions: write` (needed for artifact upload)
- Single job: `build-and-test` on `ubuntu-latest`
- CI env flags:
  - `CI: "true"` passed to format check and bootstrap/build step
- Artifact retention path:
  - `builddir/meson-logs/` uploaded as artifact `logs` under `if: ${{ always() }}`

### Dependencies
Installed via apt in CI:
- Toolchain/build system: `build-essential`, `meson`
- QA/static analysis tools: `clang`, `clang-format`, `clang-tools`
- Runtime/build libs: `libdbus-1-dev`, `libinih-dev`, `libsystemd-dev`, `systemd-dev`
- Metadata tooling: `appstream`
Other dependency points:
- Repository scripts: `./scripts/format-check.sh`, `./bootstrap.sh`, `./scripts/static-analyser-check.sh`
- Test/simulation commands: `meson test -C builddir`, `dbus-run-session -- gamemode-simulate-game`

### Integration role in repo
Acts as the main quality gate for core C/C++ style/build/test/static checks. It couples to Meson build output (`builddir`) and project-maintained scripts, so changes to tooling/scripts directly affect CI pass/fail behavior. The simulation step validates a runtime interaction path (DBus session) beyond pure unit test execution.

### Risks / fragility
- No explicit `apt-get update` before install; depends on runner image package index freshness.
- Uses `actions/checkout@v2` (older major); potential maintenance/security lag vs newer versions.
- Relies on `ubuntu-latest`, so environment drift can change behavior over time.
- Assumes `bootstrap.sh` produces `builddir`; if build dir naming changes, tests/log upload break.
- DBus simulation may be flaky if runtime assumptions change in runner environment.

### Study notes
- Execution order is deliberate: format gate before build/test saves CI time on style failures.
- `always()` artifact upload is useful for post-failure forensic analysis and should be preserved if workflow evolves.
- CI behavior is script-driven; reviewing the referenced scripts is essential for full understanding of policy (format rules, static analyzer thresholds, Meson configure options).

