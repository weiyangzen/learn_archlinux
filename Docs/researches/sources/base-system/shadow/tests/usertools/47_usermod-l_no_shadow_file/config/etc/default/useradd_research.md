# Research: sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/config/etc/default/useradd

Source group: `group-007496-301f87445352`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/47_usermod-l_no_shadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in the `47_usermod-l_no_shadow_file` scenario.
- Provides non-default, explicit values so user-management behavior can be validated deterministically during tests.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell for new users in this fixture.
- `GROUP=10`: default group ID used when relevant flags (notably `-n`) affect group creation behavior.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but intentionally commented out.

**Dependencies**
- Consumed by shadow utilities that parse `/etc/default/useradd` semantics (primarily `useradd`; indirectly relevant to user tool tests).
- Depends on test harness mounting/using this path as effective config root for the case.

**Integration role**
- Acts as controlled configuration input in a broader usertools test case focused on `usermod -l` behavior when shadow data is absent.
- Ensures predictable defaults are present even if the specific operation under test is rename-focused, helping isolate side effects and parser behavior.

**Risks / edge cases**
- `SHELL=/bin/foobar` is likely non-existent; safe in tests but risky if fixture leaks into real environment.
- `EXPIRE=2007-12-02` is historical; can trigger immediate-expiry logic, which may be intentional but brittle across implementations.
- `HOME=/tmp` could mask path/permission assumptions compared with typical `/home`.
- `GROUP=10` is distro-dependent in meaning (comment references Debian), so semantics may vary outside controlled test images.

**Study notes**
- The file is heavily comment-annotated and mirrors real distro-style defaults, useful for understanding parser expectations.
- Key learning point: test fixtures use “odd” values to make config consumption obvious and to catch silent fallback-to-default behavior.

