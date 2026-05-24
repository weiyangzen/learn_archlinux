# Research: sources/base-system/shadow/tests/cktools/pwck/08_pwck_missing_field_shadow_delete/config.txt

Source group: `group-004959-061a87567dbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/08_pwck_missing_field_shadow_delete/config.txt`

- **Purpose**: Scenario descriptor for this test case: user `foo` exists, and group metadata is intentionally inconsistent (“with typo in gshadow”).
- **Important symbols/config**:
  - `user foo`
  - `group foo with typo in gshadow`
- **Dependencies**: No direct executable dependency in this file itself; it is metadata-level input/documentation.
- **Integration role**: Likely documents (or feeds) the fixture state represented in `config/etc/*` for this case. In the provided scripts, it is not directly sourced/read.
- **Risks**:
  - Drift risk if this descriptor stops matching real fixture files (`config/etc/*`), since validation is performed against fixtures, not `config.txt`.
- **Study notes**:
  - Treat as test intent shorthand, not as the authoritative oracle for pass/fail behavior.

## `sources/base-system/shadow/tests/cktools/pwck/08_pwck_missing_field_shadow_delete/pwck.exp`

- **Purpose**: Expect-driven interaction test for `pwck` repair prompts when `/etc/shadow` has a malformed `foo` entry (missing field count) and no matching passwd relation behavior.
- **Important symbols/config**:
  - `set timeout 2`, `expect_after default { ... FAIL ... }` for strict failure behavior.
  - Interactive assertions:
    - expects `no matching password file entry in /etc/shadow`
    - expects prompt to add user `foo`; answers `no`
    - expects `invalid shadow password file entry`
    - expects delete prompt for `foo:!:12977:0:99999:7::`; answers `yes`
    - expects `pwck: the files have been updated`
    - expects exit code `2`
- **Dependencies**:
  - `/usr/bin/expect`, `/bin/sh`, `id`, `pwck`.
  - Assumes root shell prompt `# ` (it explicitly sets `PS1` and waits for `# `).
- **Integration role**:
  - Core behavioral validator of interactive `pwck` flow; invoked by `pwck.test` after test fixtures are installed.
- **Risks**:
  - **Brittle output matching**: exact message text and prompt punctuation must match `pwck` build/locale.
  - **Prompt assumption**: always expecting `# ` can fail if not run as root or shell prompt differs unexpectedly.
  - **Timing**: `timeout 2` is tight on slower CI environments.
- **Study notes**:
  - Exit code `2` and “files updated” are key semantic checks: this test validates both diagnostics and mutation path.

## `sources/base-system/shadow/tests/cktools/pwck/08_pwck_missing_field_shadow_delete/pwck.test`

- **Purpose**: Orchestrates end-to-end case setup, execution, and post-check file integrity for passwd/group/shadow/gshadow after running `pwck.exp`.
- **Important symbols/config**:
  - `set -e` for fail-fast.
  - Sources shared harness:
    - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
    - `../../../common/log.sh` (`log_start`, `log_status`)
  - Trap on EXIT: logs failure + restores config unless cleared at end.
  - Post-run file assertions via `../../../common/compare_file.pl`:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `data/shadow` (expected mutated output)
    - `/etc/gshadow` vs `config/etc/gshadow`
- **Dependencies**:
  - Shell utilities plus shared test framework scripts/perl comparator.
  - Requires writable `/etc/*` test environment (root/chroot/containerized test runner).
- **Integration role**:
  - Wrapper that converts the interactive `pwck` behavior check into a full regression test with filesystem-state verification.
- **Risks**:
  - **System file mutation risk** if run outside isolated test env.
  - **Path coupling** to repository layout (`../../../common/...`).
  - Exit trap correctness is critical; missing restore would pollute host state.
- **Study notes**:
  - `data/shadow` is the authoritative expected delta (foo line removed), confirming delete action from `pwck.exp` took effect while other account databases remain unchanged.

