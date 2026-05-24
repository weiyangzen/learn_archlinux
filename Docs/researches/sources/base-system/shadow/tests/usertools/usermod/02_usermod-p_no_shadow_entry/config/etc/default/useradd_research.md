# Research: sources/base-system/shadow/tests/usertools/usermod/02_usermod-p_no_shadow_entry/config/etc/default/useradd

Source group: `group-008023-447025450be5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/02_usermod-p_no_shadow_entry/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s user tools suite, providing a custom `useradd` defaults file to control baseline account attributes during the `usermod` scenario `02_usermod-p_no_shadow_entry`.
- Likely used to make behavior deterministic and ensure the test is not affected by host `/etc/default/useradd`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful to verify tools honor config values rather than assuming `/bin/sh` or `/bin/bash`.
- `GROUP=10`: default primary group when `-n` mode is used.
- `HOME=/tmp`: default home base path for created users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical, fixed date).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented references, documenting optional defaults not enabled here.

**Dependencies**
- Parsed by Shadow utilities (`useradd`, possibly touched indirectly by `usermod` test setup/fixtures).
- Depends on test harness mounting or redirecting config lookup to this fixture path.
- Semantics depend on Shadow config parser and date handling rules.

**Integration role**
- Acts as controlled input in a regression test focused on `usermod -p` behavior when no shadow entry exists.
- Ensures account defaults are explicit so test assertions isolate the target behavior (`usermod` + shadow-entry edge case), not ambient system defaults.

**Risks / fragility**
- `EXPIRE=2007-12-02` can trigger immediate-expired-account behavior if any test path evaluates expiry relative to runtime date.
- `SHELL=/bin/foobar` may fail in environments that validate shell existence strictly.
- `HOME=/tmp` and `GROUP=10` may collide with environment assumptions if test isolation is incomplete.

**Study notes**
- Confirm whether this file is consumed directly by `usermod` or only by prerequisite `useradd` steps in the test script.
- Check parser behavior for invalid/nonexistent shell values and whether failure is expected or ignored.
- Review test assertions for expiry-related side effects, since fixed past dates can mask or create failures.

