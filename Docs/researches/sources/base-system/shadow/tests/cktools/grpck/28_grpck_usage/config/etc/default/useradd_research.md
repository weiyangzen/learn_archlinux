# Research: sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/config/etc/default/useradd

Source group: `group-004915-c61f2a378998`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` values inside the Shadow test tree.
- Encodes default `useradd(8)` account-creation policy knobs in a controlled config file for this scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: default login shell (intentionally nonstandard-looking path).
- `GROUP=10`: default group ID when `useradd -n` is used (per inline comment).
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: days after password expiry before permanent disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented optional knobs:
  - `SKEL=/etc/skel` for skeleton files.
  - `CREATE_MAIL_SPOOL=yes` for mailbox creation.

**Dependencies**
- Parsed by Shadow `useradd` defaults-loading logic (`/etc/default/useradd` semantics).
- Behavior also depends on system/group database state (e.g., whether GID `10` exists).

**Integration role**
- Provides deterministic defaults during this `grpck` test case setup (`28_grpck_usage`), so account/group-related tooling runs against known policy values.
- Helps validate tooling behavior when defaults are unusual or constrained.

**Risks / edge cases**
- `/bin/foobar` may not exist, causing account usability issues.
- `EXPIRE=2007-12-02` is in the past, which can force immediate expiry behavior.
- `HOME=/tmp` is atypical and can create security/ownership surprises.
- `GROUP=10` is environment-sensitive if that GID maps differently or is missing.

**Study notes**
- Inline comments capture key `useradd` semantics: default behavior is user-private primary group unless `-n`/`-g` alter it.
- This fixture mixes realistic and intentionally problematic defaults, useful for robustness testing rather than production guidance.

