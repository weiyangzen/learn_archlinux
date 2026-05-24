# Research: sources/base-system/shadow/tests/subids/51_usermod_-v_invalid_range6/usermod.test

Source group: `group-007178-41cd478dd605`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/51_usermod_-v_invalid_range6/config.txt`

**Purpose**
- Defines the test fixture state for user/group membership and admin relationships for `foo`, including intentionally inconsistent `/etc/group` vs `/etc/gshadow` entries.

**Important symbols / configuration**
- Declarative lines describe identity relationships:
  - Member only in `/etc/group` (`users`)
  - Member only in `/etc/gshadow` (`tty`)
  - Normal membership (`floppy`)
  - Group admin without membership (`disk`)
  - Admin + member (`fax`)
  - Admin + member only in `/etc/gshadow` (`cdrom`)
- This mix appears designed to stress merge/sync edge cases between group databases during account operations.

**Dependencies**
- Consumed indirectly by shared test harness helpers (via `change_config`/fixture setup in common scripts).
- Depends on shadow test framework conventions for translating this text into concrete files under `config/etc/*`.

**Integration role**
- Baseline fixture for the `usermod` invalid subid-range test; helps ensure failed `usermod` parsing does not mutate complex group/admin topology.

**Risks**
- If parser semantics for “only in /etc/group” / “only in /etc/gshadow” change, fixture interpretation may drift silently.
- Inconsistent dual-database state can make failures hard to diagnose without tracing generated `config/etc/group` and `config/etc/gshadow`.

**Study notes**
- Trace where this config format is parsed in `tests/common` to understand exact mapping rules.
- Compare generated `config/etc/{group,gshadow}` before/after `change_config` when debugging flaky behavior.

---

## `sources/base-system/shadow/tests/subids/51_usermod_-v_invalid_range6/usermod.test`

**Purpose**
- Verifies `usermod -v` rejects an invalid subuid range with an out-of-range upper bound (`9223372036854775808`), returns expected exit code, emits expected error text, and leaves account databases unchanged.

**Important symbols / configuration**
- `set -e`: abort on unhandled failures.
- Harness imports:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle:
  - `save_config`, `change_config`, `restore_config`
  - failure trap: `trap 'log_status ... "FAILURE"; restore_config' 0`
- Core command under test:
  - `usermod -v 110000-9223372036854775808 foo`
- Assertions:
  - exit status must be `3`
  - stderr must match `data/usermod.err` via `diff -au`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` must match fixture versions via `compare_file.pl`

**Dependencies**
- External binary: `usermod` from shadow.
- Shared test infra: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture artifacts: `config/etc/*`, `data/usermod.err`, writable `tmp/usermod.err`.

**Integration role**
- Negative-path regression test in `subids` suite: validates parser/validation behavior for `-v` range bounds and guarantees transactional safety (no partial writes on parse failure).

**Risks**
- Exit code coupling (`3`) is brittle if upstream error-code policy changes.
- Exact stderr diff is locale/text-sensitive; message wording changes can fail test without semantic regression.
- Very large numeric literal behavior may vary if parsing implementation changes type handling.

**Study notes**
- Confirm what exit code `3` denotes in shadow’s error code mapping for `usermod`.
- Inspect neighboring `51_usermod_-v_invalid_range*` cases to infer full boundary model (min/max, signedness, overflow path).
- If failures occur, first inspect `tmp/usermod.err` and then file diffs to distinguish messaging vs state-mutation regressions.

