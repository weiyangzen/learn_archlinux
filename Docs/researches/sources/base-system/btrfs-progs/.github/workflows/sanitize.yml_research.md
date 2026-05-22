# Research: sources/base-system/btrfs-progs/.github/workflows/sanitize.yml

## Purpose
Run comprehensive tests with sanitizer builds (UBSAN, ASAN, TSAN) to catch undefined behavior, memory, and threading issues.

## Important Symbols/Config
- Workflow name: `Sanitizer checks`.
- Triggers:
- `push` on `sanitize-test`, `master`.
- Weekly cron: `12 0 * * 1`.
- Jobs: `build-ubsan`, `build-asan`, `build-tsan`.
- Sanitizer flag propagation: `D=ubsan|asan|tsan` for build and test commands.
- Test suites include cli/mkfs/check/lowmem/misc/fuzz/convert plus `test-api`; hash correctness check included.
- ASAN/TSAN jobs have libbtrfsutil/library tests commented out due to linking limitations.
- On failure uploads wildcard `tests/*-results.txt`.

## Dependencies
- Actions: checkout, upload-artifact.
- Runtime: `modprobe btrfs`, privileged test execution.
- APT deps similar to full runtime workflow.

## Integration Role
Deep runtime diagnostics layer complementing normal CI; detects classes of defects often missed by non-instrumented runs.

## Risks
- Known ASAN/TSAN exclusions leave partial coverage for library/bindings paths.
- Sanitizer runs are heavier and can be flaky/timing-sensitive.
- Execution only on selected branches/schedule may delay discovery.

## Study Notes
- Workflow is robust and close to full-suite parity with explicit transparency on temporary gaps.
