# Research: sources/base-system/shadow/tests/log/lastlog/03_lastlog_format/lastlog.test

Source group: `group-006526-52ac59190d77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/lastlog/03_lastlog_format/config.txt`

- **Purpose**: Declares required precondition for this test case: user `foo` must exist with UID `1000`.
- **Important symbols/configuration**: `user foo exists, UID 1000` is effectively test fixture metadata consumed by the surrounding test harness.
- **Dependencies**: Depends on system account state (local passwd/shadow DB).  
- **Integration role**: Ensures `lastlog` output can include a deterministic named user entry for formatting verification.
- **Risks**:
  - Test portability risk if UID `1000` is already used differently on host.
  - Fails or becomes misleading if `foo` is absent or mapped to another UID.
- **Study notes**: Treat as an external fixture contract, not runtime logic; cross-check with harness code that enforces `config.txt`.

## `sources/base-system/shadow/tests/log/lastlog/03_lastlog_format/lastlog.test`

- **Purpose**: End-to-end test validating `lastlog` output formatting/content for user `foo` after a forced login event.
- **Important symbols/configuration**:
  - `set -e`: abort on command failure.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness utilities.
  - `save_config` / `change_config` / `restore_config`: test environment mutation lifecycle.
  - `trap '...FAILURE...restore_config' 0`: default failure handling, cleared on success.
  - `> /var/log/lastlog`: resets log file to empty.
  - `TTY` probe loop over `/dev/pts/*`: predicts next PTY index.
  - Two expected outputs (`tmp/lastlog.out1`, `tmp/lastlog.out2`) to tolerate timestamp/TTY timing drift.
  - `diff -au ... || diff -au ...`: accept either expected variant.
- **Dependencies**:
  - System tools: `date`, `printf`, `lastlog`, `diff`, shell coreutils.
  - Writable `/var/log/lastlog` and visible `/dev/pts`.
  - Companion script: `login.exp`.
- **Integration role**: Verifies interaction between login accounting updates and `lastlog` reporting format in Shadow’s log test suite.
- **Risks**:
  - Host-coupled behavior (timezone/locale/device availability) despite `LC_ALL=C`.
  - Race sensitivity around PTY allocation and second-level timestamp granularity.
  - Modifies real `/var/log/lastlog`; comment notes it “will not be restored,” so isolation is important.
- **Study notes**:
  - The dual expected-file strategy is key to understanding flake mitigation.
  - Test checks full formatted line, not only presence of user, so spacing/truncation rules are in scope.

## `sources/base-system/shadow/tests/log/lastlog/03_lastlog_format/login.exp`

- **Purpose**: Drives a minimal login session as `foo` to generate/update a `lastlog` entry.
- **Important symbols/configuration**:
  - `set timeout 2`: short execution timeout.
  - `expect_after default { ... FAIL ... exit 1 }`: fail-fast catch-all on unexpected dialogue.
  - `spawn /bin/bash` then `login -f foo`: force-login flow without password prompt.
  - Expects root prompt `# ` before running login and user prompt `$ ` after.
- **Dependencies**:
  - `expect` interpreter.
  - `login` binary supporting `-f`.
  - Prompt conventions matching expected regex literals.
- **Integration role**: Acts as the event generator for `lastlog.test`; without this, no fresh login record exists to validate.
- **Risks**:
  - Prompt matching is brittle across shell configs/locales.
  - Requires privilege/context where `login -f foo` is allowed.
  - 2-second timeout may be tight on slow CI nodes.
- **Study notes**:
  - This is intentionally narrow: it validates side effects (lastlog update), not interactive login correctness.


