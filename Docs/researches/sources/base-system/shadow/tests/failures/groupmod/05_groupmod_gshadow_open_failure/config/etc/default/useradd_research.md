# Research: sources/base-system/shadow/tests/failures/groupmod/05_groupmod_gshadow_open_failure/config/etc/default/useradd

Source group: `group-005306-fbe70fb813d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupmod/05_groupmod_gshadow_open_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` within a `shadow` failure scenario (`groupmod` / `gshadow_open_failure`).
- Provides deterministic default account-creation settings so tests run with controlled config inputs.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely intentional fixture data to avoid relying on host defaults.
- `GROUP=10`: default primary group ID when relevant flags are used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: disables account 12 days after password expiration.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options (documented, inactive).

**Dependencies**
- Consumed by `useradd`/shadow tooling that reads `/etc/default/useradd` semantics.
- Behavior depends on parser support for key-value lines and comments in this format.

**Integration role**
- Lives under test `config/etc/default/...`, so it is part of an isolated test root, not system runtime config.
- Supports failure-path reproducibility by pinning defaults during the `groupmod` test environment setup.

**Risks / edge cases**
- Stale historical date (`EXPIRE=2007-12-02`) could trigger immediate-expiry behavior if exercised.
- Invalid shell path may cause failures if account creation path is executed in the test.
- `GROUP=10` assumes a matching group context in the test image/chroot.

**Study notes**
- Confirm whether this file is actually read in `05_groupmod_gshadow_open_failure` or just inherited fixture scaffolding.
- Trace test harness mount/chroot logic to see precedence versus compiled/default shadow settings.
- Check neighboring failure tests for shared fixture patterns (e.g., intentionally invalid defaults).

