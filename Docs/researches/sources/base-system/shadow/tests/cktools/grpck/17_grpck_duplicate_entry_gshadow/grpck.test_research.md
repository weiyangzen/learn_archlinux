# Research: sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/grpck.test

Source group: `group-004885-4a7b6584c73e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/config.txt`

**Purpose**
- Declares minimal test fixture metadata:
  - `user foo`
  - `group foo with typo in group`
- Indicates this case targets a malformed/duplicate `gshadow` group-entry scenario tied to group `foo`.

**Important symbols/configuration**
- `user foo`: user expected in generated test account data.
- `group foo with typo in group`: scenario label/hint; suggests intentional bad group record setup.

**Dependencies**
- Consumed indirectly by shared test harness scripts (`save_config`/`change_config`) from `../../../common/*.sh`.

**Integration role**
- Drives fixture generation for this specific `grpck` regression test case directory.

**Risks**
- Human-readable “with typo in group” is ambiguous unless harness parser behavior is known.
- If parser rules change, fixture intent may silently drift.

**Study notes**
- To fully confirm semantics, inspect common config parser in `tests/common/config.sh` and any fixture builder it calls.

---

### `sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/grpck.exp`

**Purpose**
- Automates interactive `grpck` run and validates behavior when duplicate shadow-group entry is detected and removed.

**Important symbols/configuration**
- `set timeout 2`: tight interaction timeout.
- `expect_after default { ... FAIL ... exit 1 }`: global fail-fast hook.
- Spawns `/bin/sh`, normalizes prompt to `# ` for deterministic matching.
- Expected interaction:
  - `grpck`
  - match `duplicate shadow group entry`
  - prompt `delete line 'foo:*::daemon'? `
  - send `yes`
  - expect `grpck: the files have been updated`
  - verify shell exit code `2`
- Success path prints `OK` and exits `0`.

**Dependencies**
- `expect` runtime.
- System `grpck`, shell, and `id`.
- Test environment prepared by surrounding `.test` script.

**Integration role**
- Core behavior check for this case: detects duplicate `gshadow` entry, confirms corrective edit flow and expected nonzero status (`2`).

**Risks**
- Prompt/string matching is brittle across localization/version text changes.
- Requires root prompt expectation (`# `); non-root or different shell prompts can break test.
- Very short timeout can cause flakes on slow systems.

**Study notes**
- Exit code `2` is a key contract here; compare with other `grpck` tests to map full return-code semantics.

---

### `sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/grpck.test`

**Purpose**
- End-to-end shell harness for this test case:
  1. Prepare/replace system account files with fixture.
  2. Run interactive expect script.
  3. Verify resulting account databases against expected outputs.

**Important symbols/configuration**
- `set -e`: abort on command failure.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap ... restore_config` on exit/failure
  - `change_config`
  - run `./grpck.exp`
  - compare:
    - `config/etc/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `data/gshadow` vs `/etc/gshadow`
  - mark success, restore config, clear trap.

**Dependencies**
- Common test framework functions (`log_start`, `log_status`, `save_config`, `change_config`, `restore_config`).
- `compare_file.pl`.
- Write access to `/etc/*` test files (typically root/test sandbox).

**Integration role**
- Connects fixture + interactive checker + post-state validation; ensures only `gshadow` changes as expected while other files remain aligned with fixture baselines.

**Risks**
- Operates on `/etc/*`; unsafe outside isolated test environment.
- If trap/restore fails, system account files could remain modified.
- Coupled to exact expected file snapshots; legitimate upstream formatting changes may cause false failures.

**Study notes**
- This test is a mutation test, not read-only validation.
- `data/gshadow` is the authoritative post-fix expected artifact for this scenario.

