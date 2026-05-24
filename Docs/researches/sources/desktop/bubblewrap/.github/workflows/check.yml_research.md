# Research: sources/desktop/bubblewrap/.github/workflows/check.yml

Source group: `group-009637-05b6804887c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/bubblewrap/.github/workflows/check.yml`

### Purpose
CI workflow for Bubblewrap that validates build/test/install/distribution paths on `push`/`pull_request` to `main`, plus a separate static-analysis lane with clang + CodeQL.

### Important symbols and configuration
- Workflow name: `CI checks`
- Triggers:
  - `push.branches: [main]`
  - `pull_request.branches: [main]`
- Jobs:
  - `meson` (Ubuntu):
    - Installs deps via `./ci/builddeps.sh`
    - Enables user namespaces via `./ci/enable-userns.sh` (critical for sandbox behavior)
    - Configures Meson with hardening/sanitizers:
      - `-Wp,-D_FORTIFY_SOURCE=2`
      - `-fsanitize=address`
      - `-fsanitize=undefined`
    - Runs:
      - compile (`ninja`)
      - smoke test (`bwrap --bind / / --tmpfs /tmp true`)
      - full tests (`meson test`, with `BWRAP_MUST_WORK=1`)
      - install (`meson install`)
      - dist (`meson dist`)
      - subproject-consumer scenario under `tests/use-as-subproject`
    - Failure artifacts:
      - moves Meson test logs into `test-logs`
      - uploads with `actions/upload-artifact@v4`
    - Sanitizer runtime tweak:
      - `ASAN_OPTIONS=detect_leaks=0` in smoke/test steps
  - `clang` (Ubuntu):
    - Matrix currently `language: [cpp]` (for CodeQL init)
    - Initializes/analyzes with `github/codeql-action@v2`
    - Uses `./ci/builddeps.sh --clang`
    - Builds with `CC=clang`, `-Werror=unused-variable`, `-Dselinux=enabled`

### Dependencies
- GitHub Actions marketplace actions:
  - `actions/checkout@v4`
  - `actions/upload-artifact@v4`
  - `github/codeql-action/init@v2`
  - `github/codeql-action/analyze@v2`
- Project scripts:
  - `ci/builddeps.sh`
  - `ci/enable-userns.sh`
  - `tests/use-as-subproject/assert-correct-rpath.py`
- Toolchain/runtime expected in runner:
  - Meson, Ninja, gcc/clang, CodeQL tooling, tar/find/shell utilities.

### Integration role
- Acts as the primary quality gate for:
  - correctness (`meson test`)
  - packaging/installability (`meson install`, `meson dist`)
  - embeddability as Meson subproject
  - baseline security/static checks (sanitizers + CodeQL).
- The subproject test enforces install layout expectations (`not-flatpak-bwrap` present; `bwrap` paths absent) and RPATH correctness.

### Risks / caveats
- `ubuntu-latest` drift can change behavior over time.
- `ASAN_OPTIONS=detect_leaks=0` may hide leak regressions.
- `clang` job’s CodeQL language is `cpp`; coverage assumptions should match actual code composition.
- Heavy reliance on kernel/userns behavior; CI setup script correctness is a single-point dependency.
- Log collection only on failure and specific paths; missing logs from other failure modes are possible.

### Study notes
- Read `ci/builddeps.sh` and `ci/enable-userns.sh` next to understand CI environment invariants.
- Check Meson files/tests to map what `BWRAP_MUST_WORK=1` gates.
- Verify intent of `not-flatpak-bwrap` naming and install layout in `tests/use-as-subproject`.
- Confirm whether CodeQL language config should remain `cpp` or be expanded.

