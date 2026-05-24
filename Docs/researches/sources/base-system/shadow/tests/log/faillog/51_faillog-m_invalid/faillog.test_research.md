# Research: sources/base-system/shadow/tests/log/faillog/51_faillog-m_invalid/faillog.test

Source group: `group-006492-bb1fcffdcc22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/51_faillog-m_invalid/config.txt`

**Purpose**
- Declares precondition data for this test case: user `foo` must exist with UID `1000`.

**Important symbols/configuration**
- `user foo exists, UID 1000`: fixture requirement consumed by the test harness/config utilities.

**Dependencies**
- Implicit dependency on the surrounding Shadow test framework that interprets this config format.

**Integration role**
- Provides environment assumptions before running `faillog.test`, helping make the failure-mode check deterministic.

**Risks**
- If the harness cannot create/verify `foo` UID `1000`, the test may fail for setup reasons rather than CLI behavior.

**Study notes**
- This file is declarative; behavior is defined by framework code in shared test utilities, not here.

---

## `sources/base-system/shadow/tests/log/faillog/51_faillog-m_invalid/faillog.test`

**Purpose**
- Verifies `faillog -m` rejects an invalid value (`bad`), returns exit status `3`, and prints the expected usage/error text.

**Important symbols/configuration**
- `set -e`: aborts on unhandled command failures.
- `log_start`, `log_status`: lifecycle logging (from `../../../common/log.sh`).
- `save_config`, `change_config`, `restore_config`: test-environment mutation/rollback hooks (from `../../../common/config.sh`).
- `trap '... restore_config' 0`: ensures cleanup and failure status on exit unless explicitly cleared.
- `> /var/log/faillog`: creates/truncates faillog file for test setup.
- `faillog -m bad 2>tmp/faillog.err && exit 1 || { status=$?; }`: captures expected nonzero exit without breaking `set -e`.
- `test "$status" = "3"`: asserts specific failure code.
- `diff -au data/faillog.err tmp/faillog.err`: golden-output comparison.

**Dependencies**
- External command: `faillog`.
- Shell tools: `diff`, `cat`, `rm`, `test`.
- Writable `/var/log/faillog` and local `tmp/` dir.
- Golden file: `data/faillog.err`.

**Integration role**
- Negative-path CLI contract test in Shadow’s logging/faillog suite: checks argument validation semantics (both code and message), not just failure occurrence.

**Risks**
- Test intentionally does **not** restore `/var/log/faillog`; potential side effects if run outside isolated test env.
- Hardcoded exit code `3` may break if upstream error-code policy changes.
- Output diff is locale/text sensitive; message wording changes can fail test even with correct behavior.
- Requires permissions for `/var/log/faillog`.

**Study notes**
- The `&& exit 1 || { status=$?; }` idiom enforces “must fail” while preserving captured status under `set -e`.
- Trap handling is careful: failure trap active during test, then cleared (`trap '' 0`) after explicit success + restore.

