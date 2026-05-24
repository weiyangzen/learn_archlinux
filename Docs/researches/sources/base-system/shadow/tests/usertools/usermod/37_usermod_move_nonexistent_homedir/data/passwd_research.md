# Research: sources/base-system/shadow/tests/usertools/usermod/37_usermod_move_nonexistent_homedir/data/passwd

Source group: `group-008161-6961527f50f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/37_usermod_move_nonexistent_homedir/data/passwd`

- **Purpose**
  - Static passwd fixture for shadow `usermod` test case `37_usermod_move_nonexistent_homedir`.
  - Provides a controlled account database snapshot where target user `foo` has home set to `/home/foo2`, likely used to validate behavior when moving/changing a home directory path that does not exist on disk.

- **Important symbols / configuration**
  - Standard `/etc/passwd`-style records: `name:passwd:uid:gid:gecos:home:shell`.
  - Target entry:
    - `foo:x:1000:1000::/home/foo2:/bin/false`
    - Key fields for this test are UID/GID `1000` and home path `/home/foo2`.
  - System accounts (root, daemon, nobody, etc.) are included to resemble a realistic baseline and avoid edge effects from a minimal file.

- **Dependencies**
  - Consumed by the test harness for `usermod` in shadow’s `tests/usertools` suite.
  - Semantically tied to companion fixture files in the same test directory (likely group/shadow plus filesystem setup scripts), though only this passwd content is visible here.

- **Integration role**
  - Acts as input state before invoking `usermod` options related to home directory relocation (`-d`/`-m` patterns in typical usage).
  - Enables deterministic assertions about account metadata updates versus filesystem move behavior when the source/destination home directory is missing.

- **Risks / edge considerations**
  - If the test environment accidentally creates `/home/foo2`, expected “nonexistent homedir” semantics could be invalidated.
  - Tight coupling to exact username (`foo`) and UID/GID values can break if harness assumptions change.
  - `/bin/false` shell for `foo` may affect tests that implicitly expect interactive shell behavior.

- **Study notes**
  - Focus review on how the harness distinguishes passwd entry changes from actual directory moves.
  - Check whether failure mode expectations are about exit code, warnings, or partial metadata updates.
  - Verify whether “nonexistent” refers to old home, new home, or both in this specific case.

