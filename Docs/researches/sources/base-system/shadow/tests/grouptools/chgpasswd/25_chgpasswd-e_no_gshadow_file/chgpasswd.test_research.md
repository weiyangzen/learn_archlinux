# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/25_chgpasswd-e_no_gshadow_file/chgpasswd.test

Source group: `group-005725-b6338ae0a559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/25_chgpasswd-e_no_gshadow_file/chgpasswd.test`

**Purpose**
- Regression/integration test for `chgpasswd -e` behavior when `/etc/gshadow` is missing.
- Verifies group password updates still apply via `/etc/group` without recreating `/etc/gshadow`.

**Important Symbols / Configuration**
- `set -e`: hard-fail on first command error.
- `log_start`, `log_status`: from `../../../common/log.sh`, used for test lifecycle reporting.
- `save_config`, `change_config`, `restore_config`: from `../../../common/config.sh`, used to snapshot/prepare/restore test system files.
- `trap '... restore_config' 0`: ensures cleanup and failure logging on exit unless explicitly cleared.
- Test fixture inputs:
  - Removes `/etc/gshadow`.
  - Pipes encrypted-password-style input into `chgpasswd -e`:
    - `nogroup:test`
    - `lp:test2`
- Expected-output comparisons:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `data/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - asserts `/etc/gshadow` is absent.

**Dependencies**
- Runtime tools: `sh`, `rm`, `test`, `chgpasswd`.
- Local harness scripts: `common/config.sh`, `common/log.sh`, `common/compare_file.pl`.
- Fixture files under `config/` and `data/`.

**Integration Role**
- Part of Shadow’s grouptools test suite, specifically validating fallback path when gshadow backend is unavailable.
- Confirms no unintended writes to passwd/shadow and expected mutation only in group state.

**Risks / Fragility**
- Touches real `/etc/*` paths; safety depends entirely on harness isolation/backup correctness.
- Uses fixed group names (`nogroup`, `lp`); portability may vary across distros/environments.
- `-e` assumes provided values are pre-encrypted; fixture semantics depend on expected parser behavior.
- If `compare_file.pl` semantics change (whitespace/order handling), test sensitivity may shift.

**Study Notes**
- The “Check the gshadow file...” message actually compares `/etc/shadow` to `config/etc/shadow`; this is intentional in script text but easy to misread.
- Core assertion is negative existence check (`test ! -f /etc/gshadow`), reinforcing that `chgpasswd -e` must not auto-create gshadow in this scenario.

