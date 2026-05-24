# Research: sources/base-system/dbus/test/data/dbus-installed-tests.aaprofile.in

Source group: `group-001439-affbef17e872`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/dbus/test/data/copy_data_for_tests.py`

**Purpose**
- Tiny helper script used by Meson test-data setup to copy many `(src, dst)` file pairs into the build tree.
- Creates destination parent directories before copy and reports missing/unreadable sources.

**Important symbols / behavior**
- `pairs(args)`: consumes CLI args two at a time, yielding `(src, dst)`.
- Main loop over `pairs(sys.argv[1:])`:
  - `os.makedirs(os.path.dirname(dst), exist_ok=True)`
  - `shutil.copy(src, dst)`
  - on `IOError`/`OSError`, prints `e.filename` to stdout.

**Dependencies**
- Python stdlib only: `sys`, `os`, `shutil`.
- Contract with caller: argv length should be even (`src1 dst1 src2 dst2 ...`).

**Integration role**
- Called from `test/data/meson.build` via `run_command(find_program('copy_data_for_tests.py'), files, check: true)`.
- Its stdout is parsed as a whitespace-separated list of files that failed to copy.

**Risks**
- No explicit validation for odd arg count; malformed caller args can trigger `IndexError` in `pairs`.
- Error output is only filename, not reason; debugging failures may require rerun manually.
- Prints to stdout (not stderr) by design; changing this would break Meson parsing.

**Study notes**
- This script is intentionally minimal and protocol-driven: stdout content is part of build logic.

---

## FILE: `sources/base-system/dbus/test/data/dbus-installed-tests.aaprofile.in`

**Purpose**
- AppArmor profile template for D-Bus installed tests, specifically activation/policy-denial scenarios around `test-apparmor-activation`.

**Important symbols / configuration**
- `@DBUS_TEST_EXEC@/test-apparmor-activation { ... }`: top-level profile path is substituted at configure time.
- Broad allow rules (`/** mrix`, `dbus (send, receive, bind)`, `network`, `signal`) indicate low confinement except targeted denies.
- Hat/subprofiles:
  - `^caller`: simulates activating client; contains targeted `deny dbus send peer=(...)` rules.
  - `^com.example.ReceiveDenied`: used to verify XML policy behavior.
  - `^com.example.SendDeniedByAppArmorLabel`: existence-only helper profile referenced by `^caller`.
  - `^com.example.ReceiveDeniedByAppArmorLabel`: denies receive from `//caller`.
- Includes AppArmor abstractions (`change_profile`, `base`, etc.) and tunables (`global`, `sys`).

**Dependencies**
- AppArmor enabled kernel/userspace.
- D-Bus with AppArmor mediation support in test environment.
- Meson/configure substitution for `@DBUS_TEST_EXEC@`.

**Integration role**
- Generated and consumed as test fixture data; paired with systemd activation `.service` test files and D-Bus policy tests in this directory set.

**Risks**
- Heavily relies on exact profile labels/paths; install path changes can invalidate deny-match expectations.
- Uses permissive wildcard allows; accidental broadening/narrowing may hide regressions or cause flaky failures.
- One deliberately nonexistent label is part of test semantics; “cleanup” edits could break intent.

**Study notes**
- Distinguish “security profile” vs “test oracle”: many rules are present to shape deterministic pass/fail cases, not to harden runtime.

---

## FILE: `sources/base-system/dbus/test/data/meson.build`

**Purpose**
- Defines, configures, installs, and build-tree-copies D-Bus test data files used by the test suite.

**Important symbols / configuration**
- `data_to_install`: static fixtures copied/installed as-is (auth scripts, valid/invalid configs, message blobs, systemd activation files, sha1 vectors).
- `data_in_to_install`: `.in` templates requiring `configure_file(...)` with `test_data_config`.
- `install_tests` gate:
  - installs data under `test_exec_dir / 'data'`
  - adds `subdir('installable')`
  - on Unix, registers `session.conf`/`system.conf` install symlinks pointing to `${prefix}/${datadir}/dbus-1/...`.
- Meson limitation workaround:
  - `output: file.underscorify()` because configured output cannot contain subdirs.
- Build-dir hydration:
  - Builds `files` list as alternating src/dst pairs.
  - Adds generated bus configs (`session.conf`, optionally `system.conf`) when `message_bus`/`platform_unix`.
  - Runs `copy_data_for_tests.py`; parses stdout into `files_not_found`; hard-fails via `error(...)` if any missing.

**Dependencies**
- Meson features: `configure_file`, `install_data`, `run_command`, `underscorify`, option variables (`install_tests`, `message_bus`, `platform_unix`).
- Local helper script `copy_data_for_tests.py`.
- Upstream build outputs (`bus/session.conf`, `bus/system.conf`) when relevant.

**Integration role**
- Central fixture pipeline for tests under `test/data`, bridging source templates, configured outputs, and runtime test layout expectations.
- Connects install-time artifacts and in-build test execution paths.

**Risks**
- Large hand-maintained file lists are drift-prone (missing entries, stale paths).
- `copy_data_for_tests.py` stdout protocol is fragile; script output format changes would break failure detection.
- `.underscorify()` name mapping can obscure provenance and complicate debugging if collisions occur.
- Conditional branches (`message_bus`, `platform_unix`, `install_tests`) can create environment-specific coverage gaps.

**Study notes**
- This file is effectively the test data manifest plus transformation graph; when debugging fixture issues, trace: source list -> configure step -> copy step -> runtime path.

