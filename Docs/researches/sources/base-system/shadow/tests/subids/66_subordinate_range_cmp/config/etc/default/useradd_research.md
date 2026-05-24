# Research: sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config/etc/default/useradd

Source group: `group-007240-fab98c8ce6b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `useradd` defaults (`/etc/default/useradd`) used in the `subids/66_subordinate_range_cmp` test scenario.
- Provides deterministic baseline defaults so test behavior is reproducible when `useradd` is invoked without explicit flags.

**Important Symbols / Configuration**
- `SHELL=/bin/foobar`: default login shell (intentionally unusual/nonstandard path).
- `GROUP=10`: default primary group only when `-n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented but relevant knobs: `SKEL`, `CREATE_MAIL_SPOOL`.

**Dependencies**
- Parsed by Shadow `useradd(8)` config-reading logic for `/etc/default/useradd`.
- Behavior also depends on CLI options (`-n`, `-g`) and broader account-creation code paths in Shadow tests.

**Integration Role**
- Acts as controlled input for test assertions around account creation behavior while subid/subordinate-range comparison logic is exercised.
- Ensures defaults are explicit rather than inheriting host system settings.

**Risks / Edge Cases**
- `SHELL=/bin/foobar` may be nonexistent; useful for testing parsing/default propagation, but risky if a test assumes shell validity.
- `EXPIRE=2007-12-02` is far in the past; can trigger immediate-expiry semantics and date-sensitive behavior.
- `HOME=/tmp` and fixed `GROUP=10` can differ from distro norms, potentially masking real-world defaults if reused outside this test context.

**Study Notes**
- This file is configuration-only; no executable logic.
- Key for understanding failures: distinguish “config parse/default application” issues from “subid comparison” issues, since this fixture can independently alter account attributes.

