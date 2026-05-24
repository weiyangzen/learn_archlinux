# Research: sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/lastlog.test

Source group: `group-006523-4d31878afdb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/config.txt`

**Purpose**
Defines account/group fixture assumptions for the `02_lastlog_usage` test scenario.

**Important symbols / configuration**
- Commented credential notes:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- User/group fixture lines for `foo`:
  - membership/admin combinations across `users`, `tty`, `floppy`, `disk`, `fax`, `cdrom`
  - deliberate split cases like “only in `/etc/group`” vs “only in `/etc/gshadow`”

**Dependencies**
- Consumed indirectly by test harness helpers (`save_config`, `change_config`, `restore_config`) sourced in the test script.
- Relies on shadow test framework conventions for parsing/applying this fixture text (implementation not shown here).

**Integration role**
- Provides a controlled passwd/group/gshadow state so tests run deterministically.
- Even for a usage-message test, this fixture keeps environment setup consistent with other `lastlog` tests in the directory.

**Risks**
- Plaintext password hints in repo fixtures can normalize insecure patterns (even if test-only).
- Drift risk if fixture semantics change in harness but text format remains undocumented.
- Asymmetric `/etc/group` vs `/etc/gshadow` entries may cause confusing failures if reused outside intended tests.

**Study notes**
- Verify where `change_config` reads this file to understand exact grammar and mapping.
- Compare with sibling test fixture files to see whether these user/group edge cases are common scaffolding or specific to this case.

---

## `sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/lastlog.test`

**Purpose**
Checks that `lastlog -h` prints the expected usage/help text.

**Important symbols / configuration**
- `set -e`: abort on first failing command.
- `cd $(dirname $0)`: run relative to script directory.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `log_start ...`
  - `save_config` / `change_config` / `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Core assertion:
  - `lastlog -h > tmp/usage.out`
  - `diff -au data/usage.out tmp/usage.out`

**Dependencies**
- External command: `lastlog`.
- Shared test harness functions from `common/*.sh`.
- Golden output file: `data/usage.out`.
- Writable `tmp/` directory.

**Integration role**
- A golden-file regression test in shadow’s logging/`lastlog` suite.
- Ensures CLI help output stability (useful for users, docs parity, and packaging QA).

**Risks**
- Brittle against harmless formatting/text changes in help output (localization/version tweaks).
- Assumes `lastlog -h` exits successfully and emits deterministic text.
- If `tmp/` is missing, test fails for environment reasons rather than behavior.

**Study notes**
- Check whether the suite pins locale (`LC_ALL=C`) elsewhere; if not, output comparisons may be locale-sensitive.
- Confirm cleanup robustness: this script restores config both in trap and explicit success path (intentional, but worth verifying helper idempotency).

