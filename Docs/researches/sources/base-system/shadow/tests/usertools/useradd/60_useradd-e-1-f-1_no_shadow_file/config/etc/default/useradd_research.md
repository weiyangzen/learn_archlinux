# Research: sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/config/etc/default/useradd

Source group: `group-007935-54ba64e334a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/config/etc/default/useradd`

**Purpose**
This is a test fixture for `useradd(8)` defaults, scoped to the `60_useradd-e-1-f-1_no_shadow_file` scenario. It supplies deterministic `/etc/default/useradd` values so the test can verify behavior of `-e`/`-f` handling when shadow state is constrained (`no_shadow_file` case).

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell to make default-shell sourcing observable.
- `GROUP=10`: default group used with `-n` per comment; helps verify group-selection logic.
- `HOME=/tmp`: forces non-default home base for easy assertion.
- `INACTIVE=12`: default inactivity lockout days after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are commented, so those defaults should come from built-in behavior or other config layers.

**Dependencies**
- Parsed by `useradd` from `/etc/default/useradd`.
- Interacts with CLI flags (`-e`, `-f`, `-n`, `-g`) and likely other account-policy sources (for example `login.defs`) depending on implementation order.

**Integration role in tests**
- Provides baseline defaults to confirm whether explicit CLI values (notably `-e -1` and `-f -1` in this test family) override, clear, or bypass configured defaults.
- Supports reproducible assertions in an isolated test root.

**Risks / edge cases**
- Very old `EXPIRE` date and fake shell path may trigger failures unrelated to target behavior if validation paths change.
- `GROUP=10` may be ambiguous across distros unless the test environment controls group DB strictly.
- Commented options can cause drift if upstream defaults change.

**Study notes**
- Key thing to inspect in related test logic: precedence order of CLI vs `/etc/default/useradd`.
- In the `no_shadow_file` context, verify whether `EXPIRE`/`INACTIVE` are ignored, stored elsewhere, or error out when shadow entries are unavailable.

