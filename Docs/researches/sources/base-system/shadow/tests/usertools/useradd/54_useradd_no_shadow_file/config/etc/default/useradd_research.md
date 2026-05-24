# Research: sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/config/etc/default/useradd

Source group: `group-007911-902ed811ca71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/config/etc/default/useradd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/54_useradd_no_shadow_file/config/etc/default/useradd)

**Purpose**  
Test fixture for `useradd` defaults (`/etc/default/useradd`) in scenario `54_useradd_no_shadow_file`; provides explicit baseline values the test can assert against.

**Important symbols / configuration**  
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify default shell propagation.
- `GROUP=10`: default primary group only when `-n` is used (per comments).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: post-password-expiry disable window.
- `EXPIRE=2007-12-02`: default account expiry date (fixed historical date).
- `SKEL` and `CREATE_MAIL_SPOOL` are present but commented out, so inactive.

**Dependencies**  
- Parsed by `useradd(8)` logic that reads `/etc/default/useradd`.
- Behavioral interaction with CLI flags (`-n`, `-g`) as noted in comments.

**Integration role**  
- Acts as controlled input under `shadow/tests/usertools/useradd/...`.
- Likely paired with this test’s “no shadow file” condition to isolate how defaults are applied without normal shadow-backed account state.

**Risks / gotchas**  
- `EXPIRE=2007-12-02` would create immediately expired accounts in real use; safe only as test data.
- `/bin/foobar` may be nonexistent; can trigger shell validation/behavior differences.
- `HOME=/tmp` and `GROUP=10` are environment-specific assumptions outside test context.

**Study notes**  
- Verify precedence: CLI args vs file defaults vs compiled defaults.
- Check whether absence of `/etc/shadow` changes handling of `INACTIVE`/`EXPIRE`.
- Confirm commented keys are ignored (not treated as empty values).

