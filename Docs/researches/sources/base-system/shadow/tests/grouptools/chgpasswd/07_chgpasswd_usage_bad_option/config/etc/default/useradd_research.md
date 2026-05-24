# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/config/etc/default/useradd

Source group: `group-005677-cc3915dd4da5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `chgpasswd` test case (`usage_bad_option`) that provides a synthetic `/etc/default/useradd`.
- Encodes non-default, easily recognizable values to ensure tooling reads config deterministically and to avoid relying on host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell, useful to detect whether defaults are being consumed.
- `GROUP=10`: fixed default primary group when `useradd -n` path is exercised.
- `HOME=/tmp`: nonstandard default home base to make side effects obvious in tests.
- `INACTIVE=12`: default post-expiry disable interval.
- `EXPIRE=2007-12-02`: static historical expire date; useful for reproducible parsing behavior.
- Commented options:
  - `SKEL` (skeleton directory)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by Shadow `useradd`-related logic expecting `/etc/default/useradd` key-value format.
- Indirectly relevant to tests that run account/group tools in a controlled config root.
- Depends on test harness mounting/pointing tools to this `config/etc/default/useradd` rather than system `/etc`.

**Integration role**
- Part of test environment under `tests/grouptools/chgpasswd/...`, even though content is `useradd` defaults.
- Likely shared fixture structure across grouptools tests, validating option-handling paths with isolated config trees.

**Risks / edge cases**
- `EXPIRE` fixed to past date can trigger immediate-expiry semantics if a test unexpectedly uses it.
- `SHELL=/bin/foobar` may fail account creation in stricter validation paths.
- `HOME=/tmp` could collide with existing temp-state if isolation is weak.
- If harness accidentally uses host `/etc/default/useradd`, test intent is lost (false pass/fail risk).

**Study notes**
- Verify which binaries in this specific test actually read `/etc/default/useradd`; `chgpasswd` itself may not, but surrounding setup tools might.
- Check harness flags (e.g., chroot/prefix options) to confirm this file is active input, not inert fixture residue.
- Compare with neighboring test fixtures to see which fields are intentionally varied versus copied template defaults.

