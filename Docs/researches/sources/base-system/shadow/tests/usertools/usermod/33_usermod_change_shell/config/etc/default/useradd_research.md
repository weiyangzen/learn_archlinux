# Research: sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/config/etc/default/useradd

Source group: `group-008144-eb7faa0c1808`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/33_usermod_change_shell/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usermod` test case (`33_usermod_change_shell`) that supplies a controlled `/etc/default/useradd` file. It pins account-creation defaults so shell-change behavior can be tested predictably.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard default login shell; likely intentional to verify shell-handling logic.
- `GROUP=10`: default group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out.

### Dependencies
- Consumed by Shadow account tools that read `/etc/default/useradd` (especially `useradd`, and indirectly related flows tested around `usermod`).
- Behavior depends on tool semantics for flags like `-n` and default shell/home/expiry handling.

### Integration role
Acts as deterministic config input under test-local `config/etc/default/useradd`, isolating test behavior from host system defaults and making shell-change assertions reproducible.

### Risks
- `SHELL=/bin/foobar` may not exist; good for tests, unsafe if mistakenly used outside test scope.
- `EXPIRE=2007-12-02` is long-expired; can cause immediate-expiry behavior if reused inadvertently.
- `HOME=/tmp` is permissive and insecure for real systems.
- Comments can drift from actual implementation semantics over time.

### Study notes
- This fixture emphasizes edge/default-path validation rather than realistic deployment values.
- When reviewing related tests, check whether assertions rely on invalid shell path acceptance/rejection and how `usermod` interacts with preexisting `useradd` defaults.

