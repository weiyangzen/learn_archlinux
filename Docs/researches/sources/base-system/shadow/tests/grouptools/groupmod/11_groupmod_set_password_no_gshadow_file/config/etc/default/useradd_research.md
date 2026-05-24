# Research: sources/base-system/shadow/tests/grouptools/groupmod/11_groupmod_set_password_no_gshadow_file/config/etc/default/useradd

Source group: `group-006203-28b41c78860f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/11_groupmod_set_password_no_gshadow_file/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used within a `shadow` grouptools test scenario.
- Provides deterministic, non-default account-creation settings so test behavior is reproducible and isolated from host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful for detecting whether defaults are being consumed.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before account disablement.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical date).
- Commented options:
  - `SKEL` (skeleton files source).
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle).

**Dependencies**
- Consumed by `useradd(8)` from shadow-utils.
- Indirect dependency on test harness setup that mounts/copies this file into test root (`config/etc/default/useradd` path convention suggests fixture injection).

**Integration role**
- Although the test case name targets `groupmod`/gshadow behavior, this file establishes account-management defaults in the same sandbox, preventing ambient system config from altering setup steps (e.g., creating users/groups as test preconditions).

**Risks / edge cases**
- `EXPIRE=2007-12-02` can force immediate-expired accounts in modern test dates, potentially causing side effects if user creation/login state is exercised.
- `SHELL=/bin/foobar` may fail if any test path validates shell existence.
- `HOME=/tmp` may blur per-user isolation if multiple test actors are created.
- `GROUP=10` assumes GID semantics in test image; mismatch could create nondeterminism.

**Study notes**
- Verify whether this specific test actually invokes `useradd`; if not, this fixture may be inherited boilerplate.
- Check harness logic for how `config/etc/default/useradd` is overlaid into chroot/container to confirm precedence over host config.
- Correlate with neighboring test fixtures to see which defaults are intentionally stress-testing parser/behavior vs. merely fixed baselines.

