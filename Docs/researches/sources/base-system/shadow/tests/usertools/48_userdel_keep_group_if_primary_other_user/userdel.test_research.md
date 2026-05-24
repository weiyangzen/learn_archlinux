# Research: sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/userdel.test

Source group: `group-007498-dc5fecd44370`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/config.txt`

**Purpose**
- Declares the test fixture condition: user `foo` is in group `users` via `/etc/group` only.

**Important symbols/configuration**
- Human-readable scenario line, not executable logic.
- Encodes the precondition for `userdel` behavior under test (shared primary-group usage edge case).

**Dependencies**
- Consumed indirectly by the test harness/setup logic (`save_config`/`change_config` in sibling test script and common helpers), not by shell execution directly.

**Integration role**
- Provides case-specific metadata/state expectation for test case `48_userdel_keep_group_if_primary_other_user`.
- Anchors why deletion should preserve group membership structures used by others.

**Risks**
- Ambiguous phrasing (“according to /etc/group only”) could be misread without broader fixture files.
- If fixture generation diverges from this statement, test intent and actual state can drift.

**Study notes**
- Treat as scenario documentation for fixture semantics.
- Cross-check with actual fixture `data/*` files when validating assumptions.

---

## `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/userdel.test`

**Purpose**
- Regression/behavior test ensuring `userdel foo` does **not** remove the user’s group when that group is still needed (primary group of another user).

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- `log_start`, `log_status`: standardized test logging.
- `save_config`, `change_config`, `restore_config`: environment snapshot/apply/rollback hooks.
- `trap '... restore_config' 0`: guarantees cleanup on exit path.
- `userdel foo 2>tmp/userdel.err`: captures stderr for expected warning/failure text validation.
- `diff -au data/userdel.err tmp/userdel.err`: strict message check.
- `../../common/compare_file.pl ...`: canonical file-content assertions for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shell environment with `userdel`, `diff`, `cat`, `rm`.
- Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
- Expected artifacts under local `data/` and `config/` plus writable `tmp/`.
- Perl comparator script `../../common/compare_file.pl`.

**Integration role**
- Part of shadow’s usertools test suite validating account/group lifecycle invariants.
- Protects against regressions where deleting a user incorrectly cascades into group deletion or metadata corruption.
- Verifies both diagnostic output and final system file states.

**Risks**
- Highly coupled to exact stderr text (`diff` on full file), so benign wording changes can fail test.
- Requires controlled fixture mutation of `/etc/*`-style files; brittle outside isolated test environment.
- Trap behavior depends on shell semantics and correct helper implementations.

**Study notes**
- This is a stateful integration-style test, not a unit test.
- Key assertion pattern: operation + stderr contract + full-file post-state verification.
- Useful exemplar for writing negative-path CLI tests with deterministic rollback.

