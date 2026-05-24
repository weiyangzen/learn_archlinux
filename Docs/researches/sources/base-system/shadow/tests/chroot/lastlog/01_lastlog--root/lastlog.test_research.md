# Research: sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/lastlog.test

Source group: `group-004719-7c8f313999e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config.txt`

- **Purpose:** Scenario/config fixture notes for a chrooted `lastlog` test case; documents test account/group state and plaintext test passwords used by the harness.
- **Important symbols / configuration:**
- `root password: rootF00barbaz`, `myuser password: myuserF00barbaz` (commented metadata, likely consumed indirectly by shared setup scripts).
- User/group matrix for `foo`, including intentionally split membership/admin state across `/etc/group` vs `/etc/gshadow` (e.g., “only in /etc/group”, “only in /etc/gshadow”).
- **Dependencies:** Depends on the surrounding chroot test framework interpreting this config convention (not visible here), plus generated passwd/group/gshadow files.
- **Integration role:** Acts as declarative fixture input for account/group topology that other test scripts in this case rely on after `change_config` / chroot preparation.
- **Risks / quirks:**
- Plaintext password values are stored in repo fixtures (acceptable for test data but sensitive pattern).
- Split `/etc/group` vs `/etc/gshadow` entries can expose parser/consistency edge cases; useful for robustness but easy to misread during debugging.
- **Study notes:** Compare this config with `../../../common/config.sh` behavior to confirm exactly how these lines are transformed into chroot account databases.

## `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/lastlog.test`

- **Purpose:** End-to-end shell test validating `lastlog --root` behavior against a prepared chroot, specifically querying UID `424242` with an empty chroot `lastlog` file.
- **Important symbols / configuration:**
- `set -e` for fail-fast execution.
- Sources shared helpers: `../../../common/config.sh` and `../../../common/log.sh`.
- Lifecycle calls: `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`.
- Trap on exit: logs failure and cleans temp/chroot artifacts unless success path clears trap.
- Core command: `lastlog --root $PWD/tmp/root -u 424242 > tmp/lastlog.out`.
- Assertion: extracts first space-delimited field and diffs with `data/lastlog.list`.
- **Dependencies:** `lastlog`, POSIX shell utilities (`cut`, `diff`, `cat`, `rm`), test data file `data/lastlog.list`, and writable `tmp/` tree.
- **Integration role:** Verifies chroot-rooted `lastlog` output formatting/content in the shadow test suite; ensures deterministic output for a synthetic UID in an empty `var/log/lastlog`.
- **Risks / quirks:**
- `log_start` message says `"gpasswd can change a group in a chroot"`, which appears copy-pasted and mismatched to this `lastlog` test.
- Parsing with `cut -d" " -f1` is fragile if spacing changes (multiple spaces or tabs).
- Pipeline uses `cat file | cut ...` style; functionally fine but less strict than direct redirection.
- Test depends on exact expected output shape in `data/lastlog.list`; upstream format changes may cause brittle failures.
- **Study notes:** Inspect `data/lastlog.list` and shared logging/config helpers to understand expected first-column token and chroot fixture generation details.

