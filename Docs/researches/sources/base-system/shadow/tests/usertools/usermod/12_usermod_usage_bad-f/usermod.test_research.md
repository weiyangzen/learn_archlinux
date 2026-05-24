# Research: sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/usermod.test

Source group: `group-008057-ada3f5c03049`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/config.txt`

**Purpose**
- Test fixture description for a `usermod` negative-CLI case (`-f` with non-numeric value), documenting expected account/group baseline before mutation checks.

**Important symbols / configuration**
- Comments provide known credentials context:
  - root password marker
  - `myuser` password marker
- User/group topology for `foo` is intentionally irregular across databases:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` membership
  - `disk` admin
  - `fax` admin + member
  - `cdrom` admin + member only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by test harness setup (`change_config`/restore flow in sibling test script), likely to populate `config/etc/*` reference state.

**Integration role**
- Defines a non-trivial baseline to ensure failed `usermod` invocation does not accidentally “repair” or alter inconsistent group/shadow relationships.

**Risks**
- Fixture comments are human-readable, not executable assertions; drift between comments and actual `config/etc/*` files could mislead maintainers.
- Intentional inconsistency across `/etc/group` and `/etc/gshadow` can hide unrelated regressions unless explicitly checked (which this test does later).

**Study notes**
- Treat this file as scenario documentation, not the oracle; actual pass/fail oracle is file comparison against `config/etc/*` snapshots.


## `sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/usermod.test`

**Purpose**
- Verifies `usermod` rejects `-f` when argument is non-numeric (`usermod -f bar foo`), with correct exit status and usage/error output, and no system database mutations.

**Important symbols / flow**
- `set -e`: abort on unexpected failures.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup-on-exit
- Core assertions:
  1. Command must fail (`&& exit 1 || status=$?`)
  2. Exit status must equal `3`
  3. STDERR must match golden file `data/usermod.err` via `diff -au`
  4. `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`

**Dependencies**
- External command under test: `usermod`
- Golden artifact: `data/usermod.err`
- Shared utilities: `config.sh`, `log.sh`, `compare_file.pl`
- Temporary path: `tmp/usermod.err`

**Integration role**
- Negative-input contract test in shadow’s usermod suite: validates CLI argument parsing/error semantics and transactional safety (no partial writes on invalid options).

**Risks**
- Exit code `3` is hard-coded; fragile if upstream exit-code policy changes.
- Exact `diff` on error text is locale/message-format sensitive.
- Uses trap on signal `0` (shell EXIT); correctness depends on helper cleanup behavior and test environment permissions.

**Study notes**
- This is a classic “bad argument + no side effects” test pattern.
- The strongest regression guard is the quartet of file integrity checks after failure, not just exit code/output.

