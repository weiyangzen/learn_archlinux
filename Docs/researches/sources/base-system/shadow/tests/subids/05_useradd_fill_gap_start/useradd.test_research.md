# Research: sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/useradd.test

Source group: `group-006994-0530d4c1ec47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/config.txt`

- **Purpose**: Per-test config overlay file for this subids test case.
- **Important symbols/configuration**: File content is empty in the provided snapshot, so this case appears to rely on default behavior from shared test harness config.
- **Dependencies**: Indirectly consumed by `save_config`/`change_config` logic in shared scripts (`../../common/config.sh`), if that harness reads `config.txt`.
- **Integration role**: Acts as a testcase-local configuration hook; being empty is itself meaningful (no explicit overrides).
- **Risks**:
  - Behavior can silently drift if shared defaults change, since no explicit local settings pin expected values.
  - Hard to infer intent without inspecting shared config loader logic.
- **Study notes**:
  - Confirm in `../../common/config.sh` whether empty `config.txt` means “use defaults” vs “clear overrides.”
  - Track which global settings control subuid/subgid allocation start/fill-gap behavior.

## `sources/base-system/shadow/tests/subids/05_useradd_fill_gap_start/useradd.test`

- **Purpose**: End-to-end regression test verifying `useradd foo` updates account databases and allocates subordinate IDs (`/etc/subuid`, `/etc/subgid`) “at the beginning” as stated in `log_start`.
- **Important symbols/configuration**:
  - `set -e`: immediate exit on command failure.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: shared harness for environment mutation and logging.
  - `save_config` / `change_config` / `restore_config`: test setup/teardown lifecycle.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on exit unless cleared.
  - `compare_file.pl` checks exact expected content for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - `diff -au` checks `/etc/subgid` and `/etc/subuid` against golden files.
- **Dependencies**:
  - System tools: `useradd`, `diff`, POSIX shell.
  - Test assets: `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`, `data/subgid`, `data/subuid`.
  - Shared harness scripts and Perl comparator.
- **Integration role**: Validates cross-file consistency after account creation, with special focus on subid allocator placement policy; part of shadow’s subids test suite.
- **Risks**:
  - Fragile to unrelated formatting/order changes in account files (strict full-file comparisons).
  - Requires privileged/system-level test environment; accidental host mutation is possible if isolation is weak.
  - Cleanup relies on trap path correctness; unexpected shell behavior could leave modified state.
- **Study notes**:
  - Correlate expected `data/subuid`/`data/subgid` with allocator algorithm to confirm what “fill gap start” specifically asserts.
  - Review nearby subids tests to map policy variants (e.g., fill-gap middle/end vs append behavior).
  - Verify whether username/group IDs are deterministic under harness config to keep golden files stable.

