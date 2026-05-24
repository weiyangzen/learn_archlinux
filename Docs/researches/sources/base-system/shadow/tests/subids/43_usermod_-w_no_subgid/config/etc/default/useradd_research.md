# Research: sources/base-system/shadow/tests/subids/43_usermod_-w_no_subgid/config/etc/default/useradd

Source group: `group-007148-d90c4563e96f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/base-system/shadow/tests/subids/43_usermod_-w_no_subgid/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `useradd` defaults file, used in a `subids` test case (`43_usermod_-w_no_subgid`). It provides deterministic non-default settings so test behavior can validate how `usermod -w` interacts with account defaults and subgid-related state.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual default shell, useful to detect whether defaults are read/applied.
- `GROUP=10`: default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default base home directory path.
- `INACTIVE=12`: default inactive days after password expiry.
- `EXPIRE=2007-12-02`: explicit account expiry default (old fixed date, likely for predictable assertions).
- Commented optional keys:
  - `SKEL` (skeleton directory),
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle).

### Dependencies
- Parsed by Shadow utilities (`useradd`, potentially related tooling in tests).
- Coupled to this test’s isolated `/etc/default/useradd` path under `config/`.
- Semantics depend on Shadow config parser accepting key/value defaults and comments.

### Integration role
- Acts as input config in the test environment for a specific subids/usermod scenario.
- Helps verify that modifications under test do not unintentionally alter unrelated account defaults behavior.
- Supports reproducible expected outputs by pinning values instead of using host system defaults.

### Risks / edge cases
- `EXPIRE=2007-12-02` is in the past; if test logic creates accounts using this default, account state may be immediately expired (likely intentional but easy to misread).
- `SHELL=/bin/foobar` may be non-existent; tests must avoid execution paths requiring a valid shell binary.
- `HOME=/tmp` can introduce side effects if isolation is weak (shared writable location).
- `GROUP=10` assumes consistent fixture-side group mapping; mismatch can break portability if not fully sandboxed.

### Study notes
- In analysis of related tests, check whether this file is copied verbatim into chroot/test root or selectively parsed.
- Trace assertions around `usermod -w` to confirm which fields are expected to remain unchanged.
- Verify whether subgid-focused logic should be fully independent from defaults in `useradd`; this fixture likely probes that boundary.

