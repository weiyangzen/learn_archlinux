# Research: sources/base-system/shadow/tests/grouptools/groupmod/28_groupmod_usage/config/etc/default/useradd

Source group: `group-006265-2b41d501b1ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/28_groupmod_usage/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in `shadow` grouptools test case `28_groupmod_usage`.
- Provides deterministic `useradd` defaults so test behavior/messages are stable and not affected by host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for validating config parsing/echoing without relying on real shell availability.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out, so defaults are not overridden for those.

**Dependencies**
- Consumed by `useradd(8)` default-file parser behavior.
- Indirectly tied to test harness setup under `tests/grouptools/.../config` (fixture overlay/chroot-style config staging).

**Integration role**
- Although located under a `groupmod` usage test, this file supports broader account-tool default environment consistency in the test sandbox.
- Helps ensure usage/help-path tests don’t accidentally depend on machine-specific `/etc/default/useradd`.

**Risks / caveats**
- Fixture values are intentionally unrealistic (`/bin/foobar`, old `EXPIRE` date); reusing this file outside tests could break account provisioning.
- Date-format assumptions (`YYYY-MM-DD`) depend on parser expectations in target `shadow` version.
- If tests start exercising real account creation instead of usage-only flows, these values could cause side effects/failures.

**Study notes**
- Key learning point: `shadow` tests often pin low-level config files to isolate CLI behavior.
- For adjacent research, compare with other test fixtures that override `/etc/login.defs` or `/etc/default/*` to understand precedence and interaction.

