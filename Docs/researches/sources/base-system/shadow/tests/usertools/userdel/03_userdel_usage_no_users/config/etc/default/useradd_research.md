# Research: sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/config/etc/default/useradd

Source group: `group-007987-c85e18fe6de2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/03_userdel_usage_no_users/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `userdel` usage scenario (`03_userdel_usage_no_users`), providing a controlled `/etc/default/useradd` baseline.
- Ensures command behavior/help-path testing is insulated from host defaults by pinning explicit `useradd` defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value, useful to detect whether code paths read/propagate shell defaults unexpectedly.
- `GROUP=10`: fixed default group when `useradd -n` is used.
- `HOME=/tmp`: deterministic default home root.
- `INACTIVE=12`: password-expiry inactivity window.
- `EXPIRE=2007-12-02`: fixed account expiry date (old date, good for deterministic edge behavior).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented documentation, not active config.

**Dependencies**
- Consumed by Shadow tooling that parses `/etc/default/useradd` (primarily `useradd` code paths; indirectly relevant to test environment setup around user-management tools).
- Relies on the test harness mounting/using this file as the effective config instead of system-global defaults.

**Integration role**
- Acts as environment input in the `userdel` test suite folder, likely to verify that `userdel` usage behavior does not require existing users and is not coupled to unrelated `useradd` runtime defaults.
- Supports reproducible CI behavior across distros by avoiding ambient `/etc/default/useradd` differences.

**Risks / gotchas**
- If reused outside this isolated test, `SHELL=/bin/foobar` can cause account creation failures or invalid passwd entries.
- `EXPIRE=2007-12-02` may trigger immediate-expiry semantics in account-creation tests if accidentally shared.
- `GROUP=10` is distro-specific; assumptions about GID meaning may not hold universally.

**Study notes**
- In Shadow tests, config fixtures often include intentionally odd values to expose unintended coupling.
- When debugging failures, confirm whether this fixture is actually bind-mounted/read; many false negatives come from the suite silently using host `/etc/default/useradd` instead.

