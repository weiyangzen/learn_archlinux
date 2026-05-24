# Research: sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/config.txt

Source group: `group-004596-cf5e363f1f59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/chage.test`

**Purpose**
- Regression/integration test for `chage`: verifies `chage -M 12 bin` works when the target account has no existing `/etc/shadow` entry, and that a shadow entry is created/updated correctly without unintended side effects.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness helpers.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `restore_config`: snapshot and rollback system auth files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: ensures cleanup and failure status on abnormal exit.
- `change_config`: applies test fixture config before execution.
- Core command under test: `chage -M 12 bin`.
- Verification commands:
  - `compare_file.pl data/passwd /etc/passwd`
  - `compare_file.pl config/etc/group /etc/group`
  - `compare_file.pl data/shadow /etc/shadow`
  - `compare_file.pl config/etc/gshadow /etc/gshadow`

**Dependencies**
- Runtime tools/scripts: `chage`, Perl comparator `../../common/compare_file.pl`, shell.
- Test harness files from `../../common/`.
- Fixture files in local `data/` and `config/etc/`.

**Integration role**
- Part of `shadow` test suite’s `chage` cases, specifically scenario 17 (`-M` max-days option + missing shadow entry).
- Validates both behavior of the target feature and file-level integrity of passwd/group/shadow/gshadow after operation.

**Risks / edge considerations**
- Touches real `/etc/*` paths; safety depends entirely on harness isolation/restoration.
- If cleanup hooks fail, test may leave modified auth files.
- Case only checks one user (`bin`) and one option (`-M`), so broader missing-entry behavior may remain untested.

**Study notes**
- Naming says “mindays” in output string, but command uses `-M` (max days); worth noting for clarity/documentation consistency.
- Expected output artifacts (`data/shadow`) are key to understanding exact field changes.

---

### FILE: `sources/base-system/shadow/tests/chage/17_chage-M_no_shadow_entry/config.txt`

**Purpose**
- Minimal fixture config input for this test case.

**Important symbols / configuration**
- Single declaration: `group foo, GID 1000`.

**Dependencies**
- Consumed indirectly by harness/config tooling (`change_config` path), not by the shell test directly.

**Integration role**
- Provides baseline group state expected during test setup; aligns with later comparison against `config/etc/group`.

**Risks / edge considerations**
- Sparse fixture increases reliance on inherited defaults from shared harness.
- Any parser strictness around format (`group foo, GID 1000`) could affect setup if conventions change.

**Study notes**
- Keep in sync with `config/etc/group` expected file content for deterministic comparisons.

