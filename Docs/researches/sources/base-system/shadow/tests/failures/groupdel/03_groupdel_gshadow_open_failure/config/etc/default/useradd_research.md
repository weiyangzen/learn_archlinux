# Research: sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/config/etc/default/useradd

Source group: `group-005282-a35655e4e9e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/config/etc/default/useradd`

**Purpose**
- Test-fixture copy of `/etc/default/useradd` used to define default account-creation policy in this failure scenario’s mock config tree.
- Provides deterministic `useradd(8)` defaults so tests run with controlled environment values.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path (likely to avoid relying on real system shells).
- `GROUP=10`: default primary group ID when `useradd -n` behavior applies.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: explicit default account expiry date (historical/stale on purpose in fixture context).
- Commented options indicate supported knobs: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Consumed by Shadow’s `useradd` logic (configuration parser for `/etc/default/useradd` semantics).
- Implicit dependency on test harness mounting/reading this file from the fixture path instead of host `/etc/default/useradd`.

**Integration role in this test area**
- Located under `tests/failures/groupdel/.../config`, so it is part of a synthetic system state for failure testing.
- Likely supports broader fixture completeness; `groupdel` failure under `gshadow` open issues may not directly depend on these values, but keeping full account-management config avoids unrelated variability.

**Risks / gotchas**
- Invalid shell path and old expire date can trigger side effects if reused outside isolated tests.
- `GROUP=10` is distro-assumption-sensitive.
- If test code unexpectedly invokes `useradd`, these defaults could produce surprising behavior (expired accounts, `/tmp` homes).

**Study notes**
- Verify which test steps actually read this file vs. merely carrying it in fixture snapshots.
- Cross-check with Shadow documentation for exact precedence/order of `useradd` defaults vs CLI flags for interpreting fixture impact.

