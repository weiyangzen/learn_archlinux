# Research: sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config/etc/default/useradd

Source group: `group-007236-edc9b0486442`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/65_useradd_fill_gap6/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd` defaults in a Shadow test scenario (`subids/65_useradd_fill_gap6`).
- Provides controlled `/etc/default/useradd` values so test behavior is deterministic.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely used to verify raw default propagation and/or error-handling paths.
- `GROUP=10`: default primary group when `-n` is used.
- `HOME=/tmp`: default base home directory for new users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: fixed absolute expiry date (intentionally old for predictable tests).
- `SKEL` and `CREATE_MAIL_SPOOL` are commented out, so defaults/implicit behavior should apply.

**Dependencies**
- Consumed by Shadow’s `useradd(8)` default-file parser (`/etc/default/useradd` semantics).
- Depends on test harness mounting/using this config path as the effective system config during execution.

**Integration role**
- Acts as one input layer in the test stack: command-line flags + compiled defaults + this file.
- In a `subids` test context, it helps isolate subid allocation logic from unrelated system defaults by pinning account-creation defaults.

**Risks / edge cases**
- If this fixture leaks outside test isolation, it would create broken accounts (`/bin/foobar`, `/tmp` homes, expired accounts).
- Date parsing/locale handling around `EXPIRE` can cause cross-environment instability if parser behavior changes.
- Commented options mean behavior may shift if upstream defaults change.

**Study notes**
- Confirm precedence order between CLI options and this defaults file in `useradd`.
- Check which fields are actually exercised by `65_useradd_fill_gap6` vs merely present.
- Verify whether `subids` logic is expected to be independent of `GROUP/HOME/SHELL/EXPIRE` in this test.

