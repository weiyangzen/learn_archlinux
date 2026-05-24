# Folder Research: sources/arch-packaging/pacman/test/pacman

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 16
- Recursive files: 358
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/pacman/test/pacman/tests`

## Direct File Signals

### `sources/arch-packaging/pacman/test/pacman/.gitignore`

- Status: `OK`
- Minimal ignore policy for this test harness directory.
- - Pattern: `*.pyc`.

### `sources/arch-packaging/pacman/test/pacman/ChangeLog`

- Status: `OK`
- Historical release notes for pactest itself.
- - Releases documented: `0.1`, `0.2 (06/02/13)`, `0.3 (pending)`.

### `sources/arch-packaging/pacman/test/pacman/README`

- Status: `OK`
- Primary user/developer guide for pactest: environment model, test DSL, package/database modeling, and rule assertions.
- - Environment layout under test root: `var/lib/pacman`, `etc/pacman.conf`, `var/cache/pkg`, `var/log/pactest.log`, `var/pub`, `tmp`.

### `sources/arch-packaging/pacman/test/pacman/TODO`

- Status: `OK`
- Tiny backlog note for missing pactest capabilities and coverage.
- - Planned feature: script support (`makepkg`, `repo-add`, etc. typo appears as `makekpg`).

### `sources/arch-packaging/pacman/test/pacman/ldconfig.stub`

- Status: `OK`
- Shell stub used inside generated chroot-like test root to fake `ldconfig` behavior.
- - Shebang: `/bin/sh`.

### `sources/arch-packaging/pacman/test/pacman/meson.build`

- Status: `OK`
- Meson test registration file for the pactest suite, enumerating all test scripts and execution policy.
- - `pacman_tests`: large ordered list of test scripts under `tests/`.

### `sources/arch-packaging/pacman/test/pacman/pactest.py`

- Status: `OK`
- CLI entrypoint for running one or more pacman integration tests using temporary isolated roots.
- - Classes:

### `sources/arch-packaging/pacman/test/pacman/pmdb.py`

- Status: `OK`
- Database model/serializer for pactest local and sync pacman databases.
- - Helpers:

### `sources/arch-packaging/pacman/test/pacman/pmenv.py`

- Status: `OK`
- Top-level test session orchestrator: maintains shared runtime config and executes testcase files through `pmtest`.
- - Class `pmenv` with main state:

### `sources/arch-packaging/pacman/test/pacman/pmfile.py`

- Status: `OK`
- Utilities for materializing explicit files into test roots and tracking pre/post mutation snapshots.
- - `pmfile(path, content, mode=0o644)`:

### `sources/arch-packaging/pacman/test/pacman/pmpkg.py`

- Status: `OK`
- In-memory Arch package model plus archive generation/install helpers for pactest fixtures.
- - `pmpkg(name, version="1.0-1")` fields mirror package metadata:

### `sources/arch-packaging/pacman/test/pacman/pmrule.py`

- Status: `OK`
- Assertion engine for pactest rule strings (`KIND_CASE=args`) against pacman run results and filesystem/DB state.
- - `pmrule(rule)` stores raw rule, negation flag, result.

### `sources/arch-packaging/pacman/test/pacman/pmserve.py`

- Status: `OK`
- Lightweight threaded HTTP fixture server used by tests that need controlled download/HTTP behavior.
- - `pmHTTPServer`: alias subclass of `ThreadingHTTPServer`.

### `sources/arch-packaging/pacman/test/pacman/pmtest.py`

- Status: `OK`
- Per-test execution engine: loads testcase script, builds synthetic pacman root, runs pacman (optionally under wrappers), and evaluates rules.
- - Constructor seeds pacman command with:

### `sources/arch-packaging/pacman/test/pacman/tap.py`

- Status: `OK`
- Minimal TAP emitter used by pactest and Meson TAP protocol integration.
- - Global state: `todo`, `count`, `level`, `failed`.

### `sources/arch-packaging/pacman/test/pacman/util.py`

- Status: `OK`
- Shared constants and filesystem/hash helper utilities for pactest modules.
- - Path/constants:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
