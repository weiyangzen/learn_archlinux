# Research: sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/default/useradd

Source group: `group-007020-1546486d6e90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/default/useradd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/default/useradd)

**Purpose**
- Test fixture for `useradd(8)` defaults in the `shadow` subids test case `11_useradd_no_more_subgids_end`.
- Provides deterministic `/etc/default/useradd` inputs so the test can validate behavior independent of host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to test whether default shell is copied/validated.
- `GROUP=10`: fixed default primary group when `-n` is used.
- `HOME=/tmp`: overrides default base home directory.
- `INACTIVE=12`: default password inactivity lock period.
- `EXPIRE=2007-12-02`: hard-coded account expiration default.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented documentation, so not active.

**Dependencies**
- Consumed by `useradd` from the shadow suite via `/etc/default/useradd`.
- Relies on test harness mounting/copying this `config/etc/default/useradd` into a test root environment.
- Behavior depends on shadow’s parser for key/value defaults and date parsing for `EXPIRE`.

**Integration role**
- Acts as low-level config input for a specific subids boundary scenario (“no more subordinate GIDs at end”).
- Helps isolate subid allocation logic from ambient system configuration by pinning account defaults.

**Risks / edge cases**
- `SHELL=/bin/foobar` may trigger failures if test expects shell existence checks vs. pure assignment.
- `EXPIRE=2007-12-02` is historically expired; tests may produce account-expired side effects if they exercise expiry semantics.
- `HOME=/tmp` can cause cross-test interference if home creation/cleanup is not isolated.
- `GROUP=10` assumes group id availability/meaning in the test environment.

**Study notes**
- Verify in the corresponding test script whether assertions depend on shell/path validation, expiry handling, or only subgid exhaustion.
- Check if the harness uses chroot/containerized NSS/group databases; otherwise `GROUP=10` portability can drift.
- Confirm whether commented keys are intentionally ignored in parser tests or just retained from template docs.

