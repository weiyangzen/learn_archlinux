# Research: sources/base-system/shadow/tests/newusers/19_update_keep-old-home/newusers.test

Source group: `group-006670-020f7852b67a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/config.txt`

**Purpose**
- Declares initial fixture state: user `foo` already exists with password `fooPass`.
- Serves as human-readable scenario precondition for the corresponding `newusers` test case.

**Important symbols/configuration**
- `foo` and `fooPass` are the key fixture identifiers.
- No executable directives; this is descriptive test metadata.

**Dependencies**
- Indirect dependency on the test harness/process that provisions users before running `newusers.test`.
- Depends on consistency with expected data files in the same test directory (not shown here).

**Integration role**
- Anchors the test case semantics (“update existing user, keep old home”) by documenting starting account state.

**Risks**
- If this metadata diverges from actual prepared system state, test intent becomes misleading even if script behavior appears valid.
- Plaintext password in fixture notes can normalize insecure patterns (acceptable for isolated tests, but worth tracking).

**Study notes**
- Verify where `config.txt` is consumed (documentation only vs parsed by tooling) in the wider `shadow/tests` framework.
- Cross-check fixture user state setup in shared scripts (`../../common/config.sh`).

---

## FILE: `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/newusers.test`

**Purpose**
- End-to-end regression test for `newusers` behavior when updating an existing user’s home directory: new home should be created while old home remains.

**Important symbols/configuration**
- `set -e`: aborts on first failing command.
- `log_start`, `log_status`: standardized test logging via `../../common/log.sh`.
- `save_config`, `change_config`, `restore_config`: system account DB fixture management via `../../common/config.sh`.
- `trap ... 0`: failure cleanup and config restoration on script exit.
- `newusers data/newusers.list`: action under test.
- Oracle checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - Filesystem checks for `/tmp/test-newusers` (old) and `/tmp/test-newusers2` (new).
  - `stat | sort | diff` against golden outputs (`data/home_ls-a*`).

**Dependencies**
- Shell utilities: `test`, `mkdir`, `rm`, `stat`, `sort`, `diff`.
- Perl comparator script: `../../common/compare_file.pl`.
- Test fixture files: `data/newusers.list`, `data/passwd`, `data/shadow`, `data/home_ls-a`, `data/home_ls-a.old`, plus `config/etc/group` and `config/etc/gshadow`.
- Requires ability to modify system account files (`/etc/*`) in test environment.

**Integration role**
- Validates `newusers` integration with account databases and home-directory side effects.
- Guards a specific behavior boundary: updating home path should not delete legacy home content.

**Risks**
- High environment sensitivity: touches real `/etc` paths; unsafe outside isolated/containerized test runs.
- Hardcoded `/tmp/test-newusers*` paths can collide with concurrent runs.
- `stat` output format and hidden-file glob behavior may vary across platforms/locales.
- Comment (“I don't know if it's really a feature”) signals ambiguous product intent; test may encode behavior not contractually guaranteed.

**Study notes**
- Confirm whether “keep old home on home-dir change” is documented behavior or incidental implementation.
- Check if test framework serializes these tests to avoid `/tmp` and `/etc` race conditions.
- Inspect `data/newusers.list` and expected passwd/shadow diffs to understand exact field-level update semantics.

