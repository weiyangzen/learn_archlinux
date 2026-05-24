# Research: sources/base-system/systemd/test/integration-tests/integration-test-wrapper.py

Source group: `group-008943-80d2ed6c5cba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/systemd/test/integration-tests/README.md](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/README.md)

- Purpose: Operational guide for building/running systemd integration tests (mkosi + meson), iterating/debugging failures, and handling special pipelines (Ubuntu CI, Coverity, coverage, fuzzers).
- Important symbols/configuration: Documents key env toggles like `TEST_NO_QEMU`, `TEST_PREFER_QEMU`, `TEST_NO_KVM`, `TEST_MATCH_SUBTEST`, `TEST_SKIP*`, `TEST_SAVE_JOURNAL`, `TEST_JOURNAL_USE_TMP`; also mkosi overrides via `mkosi/mkosi.local.conf` (`BuildDirectory`, `CacheDirectory`, `OutputDirectory`, `NO_BUILD=1`, `ToolsTree=`).
- Dependencies: `mkosi`, `meson` (interactive mode needs >= 1.5.0), `qemu`/KVM, `autopkgtest` tooling for Ubuntu flows, Coverity tools for local defect analysis, OSS-Fuzz toolchain for fuzz validation.
- Integration role: Acts as the contract between developer workflow and CI behavior; explains why local test behavior and CI artifacts/log retrieval look the way they do.
- Risks: Easy to run stale images (mkosi image not auto-rebuilt before tests), local mkosi config can silently alter test behavior, CI infra is multi-hop (GitHub webhook -> Canonical cloud -> status reporting) and can fail in non-obvious ways.
- Study notes: Cross-check this doc with wrapper behavior in [integration-test-wrapper.py](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/integration-test-wrapper.py) and per-test definitions under `TEST-*` subdirs to understand actual execution vs documented workflow.

## FILE: [sources/base-system/systemd/test/integration-tests/integration-test-wrapper.py](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/integration-test-wrapper.py)

- Purpose: Runtime harness invoked by Meson tests to launch mkosi VMs/boots, inject unit drop-ins, collect journals, detect coredumps/sanitizer issues, and optionally aggregate coverage.
- Important symbols/configuration:
  - `Summary` dataclass (`distribution`, `release`, `architecture`, build dirs, mkosi env) sourced via `mkosi --json summary`.
  - `process_coredumps()`, `process_sanitizer_report()`, `process_coverage()` are post-run quality gates.
  - Signal handling via global `INTERRUPTED` and `onsignal()`.
  - Exit semantics: expected success is `args.exit_code` (usually `123`), skip is `77`, failures normalized to non-zero.
- Dependencies: Heavy shell-out use (`mkosi`, `journalctl`, `coredumpctl`, `tar`, `find`, `rsync`, `lcov`, `stat`, optional `gh` in GitHub Actions). Behavior depends on env variables documented in README.
- Integration role: Core bridge between Meson’s static test declaration and dynamic VM/container test execution policy (TTY vs non-TTY, firmware selection, qemu fallback/retry, journal retention, coverage extraction).
- Risks:
  - Sanitizer log parsing is regex-driven and has known temporary exception for LLVM warning patterns; parser drift can cause false fail/pass.
  - QEMU crash handling (`247`) retries once then skips, which may hide intermittent infrastructure/runtime defects.
  - Coverage pipeline assumes journal field `COVERAGE_TAR` format and specific path remapping conventions (`#` -> `/`), which is fragile if producer format changes.
- Study notes: Inspect how per-test metadata is produced in [meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/meson.build) and each `TEST-*/meson.build`; this script’s CLI is designed around those generated args.

## FILE: [sources/base-system/systemd/test/integration-tests/meson.build](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/integration-tests/meson.build)

- Purpose: Declares integration test setups, shared template defaults, imports each `TEST-*` subdir, and materializes Meson `test()` entries that call the Python wrapper.
- Important symbols/configuration:
  - Test setups: `integration` and `shell` (`TEST_SHELL=1`).
  - `integration_test_template` defines defaults (`timeout`, `storage`, `firmware`, `exit-code`, `vm`, regex filters, `tpm`, `suppress-sync`, service/unit config scaffolding).
  - Large explicit `TEST-*` directory list controls inclusion order and scope.
  - Argument assembly maps test metadata to wrapper flags (`--vm`, `--rtc`, `--tpm`, `--skip`, `--mkosi`, kernel cmdline, credentials, qemu args).
- Dependencies: Meson DSL + external `mkosi` program discovery (`mkosi.found()`); wrapper script path `integration-test-wrapper.py`.
- Integration role: Compile-time orchestration layer; converts distributed per-test definitions into runnable Meson suite `integration-tests`.
- Risks:
  - Commented limitation: no direct dependency on Meson `mkosi` target, so image freshness is manual and easy to forget.
  - Template/override key mismatches across many `TEST-*` subdirs can silently alter behavior.
  - Static directory enumeration can miss new tests if not added here.
- Study notes: Next high-value read is one representative `TEST-*/meson.build` plus one test unit script to see how entries append to `integration_tests` and override template defaults.

