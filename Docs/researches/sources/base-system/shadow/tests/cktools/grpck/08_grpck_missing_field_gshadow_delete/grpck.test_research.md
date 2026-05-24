# Research: sources/base-system/shadow/tests/cktools/grpck/08_grpck_missing_field_gshadow_delete/grpck.test

Source group: `group-004859-423cb090f6da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/08_grpck_missing_field_gshadow_delete/config.txt`
- **Purpose**: Scenario descriptor for this test case: a `group foo` exists with a malformed/mismatched `/etc/gshadow` entry.
- **Important symbols/config**:
  - `user foo`
  - `group foo with typo in gshadow`
- **Dependencies**: Consumed by the surrounding cktools test setup (`change_config` flow in shared harness), not executable itself.
- **Integration role**: Defines fixture intent for the `grpck` interactive repair path tested in this directory.
- **Risks**: Human-readable shorthand; exact malformed line content is not visible here, so behavior depends on external fixture materialization.
- **Study notes**: Treat this as metadata for fixture generation, not as authoritative data content.

### `sources/base-system/shadow/tests/cktools/grpck/08_grpck_missing_field_gshadow_delete/grpck.exp`
- **Purpose**: Automates interactive `grpck` run to verify handling of a bad `/etc/gshadow` entry with missing fields.
- **Important symbols/config**:
  - `set timeout 2` and `expect_after default ... FAIL` for strict/fail-fast behavior.
  - Expects prompts:
    - `no matching group file entry in /etc/gshadow`
    - `add group 'foo' in /etc/gshadow?` → answers `no`
    - `invalid shadow group file entry`
    - `delete line 'foo:*:'?` → answers `yes`
  - Verifies `grpck` reports updates and shell exit code `2`.
- **Dependencies**: `expect`, `/bin/sh`, `grpck` binary, root shell prompt behavior, mutable `/etc/{group,gshadow,...}` test environment.
- **Integration role**: Core behavioral assertion for this case: decline auto-add, then accept deletion of malformed `gshadow` line.
- **Risks**:
  - Very brittle to exact output strings and locale changes.
  - Assumes root prompt `# ` and interactive flow order.
  - Short timeout may cause flakes on slow systems.
- **Study notes**: Exit code `2` is used here as “files updated,” not generic failure.

### `sources/base-system/shadow/tests/cktools/grpck/08_grpck_missing_field_gshadow_delete/grpck.test`
- **Purpose**: End-to-end shell harness that prepares fixtures, runs `grpck.exp`, and validates resulting system files.
- **Important symbols/config**:
  - `set -e` for immediate failure.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config` → `change_config` → run test → `restore_config`
    - `trap ... restore_config` ensures rollback on failure.
  - Post-checks with `compare_file.pl`:
    - `/etc/passwd` vs `config/etc/passwd`
    - `/etc/group` vs `config/etc/group`
    - `/etc/shadow` vs `config/etc/shadow`
    - `/etc/gshadow` vs `data/gshadow`
- **Dependencies**: Shared cktools/common scripts, perl compare utility, permissions to modify `/etc`.
- **Integration role**: Confirms only expected database change occurred (gshadow adjusted), while other account DB files remain unchanged.
- **Risks**:
  - Operates on live `/etc` (test isolation and privilege requirements are critical).
  - Fixture correctness in `config/` and `data/gshadow` is a hard dependency.
- **Study notes**: Good example of shadow-suite pattern: mutate real files under backup/restore guard + explicit per-file regression assertions.

