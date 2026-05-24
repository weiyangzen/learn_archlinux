# Research: sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/faillog.test

Source group: `group-006501-94a86a06da3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/config.txt`

**Purpose**
- Defines account/group fixture assumptions for this test case directory.
- Documents synthetic user/group topology used by surrounding shadow test harness.

**Important symbols / configuration**
- Commented password hints:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
  - `# no testsuite password`
- Group membership/admin edge cases for `user foo`:
  - Membership present only in `/etc/group` (group `users`)
  - Membership present only in `/etc/gshadow` (group `tty`)
  - Normal member (`floppy`)
  - Group admin only (`disk`)
  - Both admin and member (`fax`)
  - Admin+member only in `/etc/gshadow` (`cdrom`)

**Dependencies**
- Consumed indirectly by test framework helpers (`save_config` / `change_config` / `restore_config`) sourced in the shell test.
- Relies on shadow test environment supporting split definitions across `/etc/group` and `/etc/gshadow`.

**Integration role**
- Acts as per-test fixture metadata so config mutation/restoration logic can create a controlled account database state before invoking `faillog`.

**Risks**
- Drift between fixture assumptions and actual helper implementation could make failures look like CLI regressions.
- Asymmetric group definitions (`/etc/group` vs `/etc/gshadow`) may introduce nondeterminism if tooling normalizes files.

**Study notes**
- This file is declarative only; no executable logic.
- Useful for understanding the harness’s intent to test account DB corner cases even when the main assertion is CLI option parsing.

---

## FILE: `sources/base-system/shadow/tests/log/faillog/54_faillog-t-r_exclusive/faillog.test`

**Purpose**
- Verifies `faillog` rejects simultaneous use of `-t` and `-r`.
- Confirms both exit status and usage/error text.

**Important symbols / configuration**
- `set -e`: fail-fast behavior for unexpected command failures.
- Harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on exit
- Core assertion flow:
  - Run: `faillog -t 1 -r 2>tmp/usage.out`
  - Expect nonzero; capture `status=$?`
  - Assert `status == 2`
  - Assert stderr exactly matches baseline via `diff -au data/usage.out tmp/usage.out`

**Dependencies**
- External binary: `faillog` from shadow utilities.
- Common harness functions from sibling `common/` scripts.
- Expected output fixture: `data/usage.out`.
- Writable temp path: `tmp/usage.out`.
- Standard tools: `diff`, `cat`, POSIX shell.

**Integration role**
- Negative CLI-compatibility test in the `faillog` logging test suite.
- Guards behavior contract for mutually exclusive options and stable diagnostic output.

**Risks**
- Exact `diff` on usage text is brittle across localization, punctuation, or upstream wording changes.
- Hard-coded exit code `2` may vary if argument parsing implementation changes.
- Requires deterministic stderr formatting/environment (locale not explicitly pinned in this script).

**Study notes**
- Pattern `cmd && exit 1 || status=$?` is intentional: test fails if command unexpectedly succeeds.
- Cleanup discipline is strong: trap-based restore plus explicit success path (`trap '' 0`) avoids fixture leakage.

