# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256/02_chgpasswd.test

Source group: `group-005145-8d4bd2c35eee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA256/01_chpasswd.test`

### Purpose
Validates `chpasswd` behavior under the `login.defs_SHA256` test profile by updating an existing account password (`nobody:test`) and asserting exact `/etc` file outcomes, especially `/etc/shadow` hashing/content.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: ensures relative paths resolve from test directory.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports harness helpers.
- `save_config` / `restore_config`: snapshot and rollback system config state.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on abnormal exit.
- `change_config`: applies test fixture/config (likely including SHA256 policy via `login.defs`).
- `echo nobody:test | chpasswd`: operation under test.
- `compare_file.pl` checks:
  - expected `config/etc/passwd` vs `/etc/passwd`
  - expected `config/etc/group` vs `/etc/group`
  - expected `01_chpasswd/shadow` vs `/etc/shadow`
  - expected `config/etc/gshadow` vs `/etc/gshadow`

### Dependencies
- Shadow utilities: `chpasswd`.
- Test harness scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture files under `config/etc/*` and `01_chpasswd/shadow`.
- Sufficient privileges to write `/etc/shadow`.

### Integration role
Acts as a regression test in the crypt-policy matrix (`login.defs_SHA256`), confirming password update side effects are constrained to expected files and expected crypt output.

### Risks
- Test description says “Add a new user,” but action modifies `nobody`; naming mismatch can mislead maintenance.
- Hard dependency on fixture baseline; fragile if distro defaults/users differ.
- Requires root-like execution context; otherwise false failures.
- Compares full system files, so unrelated environmental drift can break test.

### Study notes
- Confirm what `change_config` sets (especially `ENCRYPT_METHOD`/rounds) to interpret expected shadow hash format.
- Verify why `01_chpasswd/shadow` is custom while other expected files come from `config/etc`.
- Check whether `nobody` is guaranteed present in all target environments.

---

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA256/02_chgpasswd.test`

### Purpose
Tests `chgpasswd` group-password update (`nogroup:test`) under the SHA256 login.defs fixture and validates resulting `/etc/gshadow` while ensuring unrelated account/group files remain as expected.

### Important symbols / configuration
- Same harness pattern as previous test: `set -e`, directory switch, sourced helpers, save/restore, exit trap, `change_config`.
- Core action: `echo nogroup:test | chgpasswd`.
- File assertions:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `02_chgpasswd/gshadow` vs `/etc/gshadow` (primary expected delta)

### Dependencies
- Shadow utility: `chgpasswd`.
- Shared harness and comparator scripts.
- Fixture data under `config/etc/*` and `02_chgpasswd/gshadow`.
- Privileged access to modify `/etc/gshadow`.

### Integration role
Provides coverage for group-password crypt behavior in the SHA256 policy test suite, complementing user-password coverage from `01_chpasswd.test`.

### Risks
- Assumes `nogroup` exists and is in expected initial state.
- Full-file comparison can fail due to unrelated environment differences.
- Privilege/environment coupling may reduce portability across CI setups.

### Study notes
- Inspect expected `02_chgpasswd/gshadow` to confirm crypt prefix/format tied to SHA256 config.
- Cross-check whether `chgpasswd` crypt algorithm is driven by the same `login.defs` knobs as `chpasswd` in this harness.
- Compare with analogous tests for other crypt methods to see matrix consistency.

