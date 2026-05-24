# Research: sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/groupadd.test

Source group: `group-005256-2abab4c1d623`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/config.txt`
- **Purpose:** Minimal scenario descriptor for the test case: initial presence of group `foo` with `GID 1000`.
- **Important symbols/configuration:** Single declarative line: `group foo, GID 1000`.
- **Dependencies:** No direct shell/runtime logic in this file; it is data/metadata for the test fixture.
- **Integration role:** Aligns this failure test with other shadow test directories that carry a `config.txt` summary. In the provided script, this file is **not referenced directly**, so its operational effect depends on external tooling/conventions not shown here.
- **Risks:** Potential drift risk if humans update fixture files (`config/etc/*`, `data/*`) but forget this descriptor.
- **Study notes:** Treat as documentation-level fixture context unless you confirm a harness parser consumes `config.txt`.

### `sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/groupadd.test`
- **Purpose:** Verifies `groupadd` failure handling when writing `/etc/gshadow` fails at rename time, and checks rollback/partial-update behavior.
- **Important symbols/configuration:**
  - `set -e` for fail-fast script behavior.
  - `LD_PRELOAD=../../../common/rename_failure.so` injects rename failure.
  - `FAILURE_PATH=/etc/gshadow` targets the failing rename path.
  - Expects exit status `10` from `groupadd`.
  - Exact stderr match via `diff -au data/groupadd.err tmp/groupadd.err`.
  - State validation via `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies:**
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`).
  - `../../../common/log.sh` (`log_start`, `log_status`).
  - `../../../common/rename_failure.so`, `../../../common/compare_file.pl`.
  - System command under test: `groupadd`.
- **Integration role:** Part of the shadow “failures” suite; uses shared harness lifecycle (save baseline, apply fixture config, run fault-injected command, assert output/status/files, restore system files).
- **Risks:**
  - Brittle stderr golden-file assertion (message wording/format/localization changes can fail test).
  - Assumes support for `LD_PRELOAD` fault injection and expected exit-code contract.
  - Modifies real `/etc/*` paths; depends on correct isolation/cleanup. Trap helps, but abrupt process kill can still leave residue.
- **Study notes:**
  - The `cmd && exit 1 || { status=$?; }` pattern is intentional: it fails the test if `groupadd` unexpectedly succeeds, otherwise captures nonzero status.
  - `data/group` includes newly added `foo`, while `config/etc/gshadow` is expected unchanged, demonstrating asymmetric write behavior under induced gshadow rename failure.

