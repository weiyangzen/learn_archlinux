# Research: sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/config/etc/default/useradd

Source group: `group-008015-267bfb49569a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in the `shadow` test scenario `userdel_del_homedir_symlink`.
- Provides deterministic, non-default account-creation settings so related test setup/teardown behavior is controlled.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual default shell value to verify config loading and avoid relying on host defaults.
- `GROUP=10`: default group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default base home directory, relevant to tests around home-dir handling and deletion logic.
- `INACTIVE=12`: inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: explicit account expiry date (historical date, useful for deterministic aging/expiry behavior).
- Commented options indicate optional knobs not active in this fixture: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Consumed by `useradd(8)` semantics in the test environment.
- Indirectly affects `userdel` test behavior because users created with these defaults determine home/group/shell state later deleted or inspected.
- Depends on shadow-utils parsing of `/etc/default/useradd` key-value format.

**Integration role in this test area**
- Acts as part of a synthetic `/etc` tree under test config.
- Ensures user accounts created during the test have predictable defaults, which is critical when asserting symlink/home-directory deletion behavior in `userdel`.

**Risks / edge considerations**
- `HOME=/tmp` can increase collision risk if isolation is weak across tests.
- Hardcoded `GROUP=10` assumes fixture-controlled group mapping; may be fragile if test harness leaks host group state.
- Very old `EXPIRE` date may trigger behavior differences if date parsing/validation changes across versions.
- Nonexistent shell path (`/bin/foobar`) is useful for robustness checks but may fail in stricter validation paths.

**Study notes**
- Compare with neighboring `userdel` test fixtures to see which defaults are intentionally varied per case.
- Trace where this file is mounted/copied into the test root to confirm scope and isolation guarantees.
- Verify whether test assertions explicitly depend on each field or only on `HOME`/group-related values.

