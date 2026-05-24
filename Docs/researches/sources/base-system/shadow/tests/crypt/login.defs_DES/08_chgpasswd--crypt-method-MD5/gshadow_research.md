# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/08_chgpasswd--crypt-method-MD5/gshadow

Source group: `group-005136-13ceb2012c4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/08_chgpasswd--crypt-method-MD5/group`
- **Purpose**: Baseline `/etc/group` fixture for a Shadow test case focused on `chgpasswd` crypt-method behavior.
- **Important symbols/config**:
  - Standard system groups with fixed GIDs (`root:0`, `shadow:42`, `users:100`, `nogroup:65534`).
  - `nogroup` has no listed members here (membership expectations appear in `gshadow` instead).
- **Dependencies**:
  - Must stay aligned with `passwd` GID assignments and `gshadow` group names.
- **Integration role**:
  - Provides deterministic group database input so password/group update tools run against known IDs/names.
- **Risks**:
  - Group/GID drift vs `passwd` can invalidate test assumptions.
  - Missing/extra groups may change tool behavior in subtle ways.
- **Study notes**:
  - Compare with sibling test directories to see what fields are intentionally varied vs inherited baseline.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/08_chgpasswd--crypt-method-MD5/gshadow`
- **Purpose**: Baseline `/etc/gshadow` fixture, including an assertion-like marker for MD5-related output.
- **Important symbols/config**:
  - Most entries use `*` (locked/disabled group password state).
  - `nogroup:@PASS_MD5 test@::` is the standout token; it appears to be a placeholder/check target tied to MD5 processing in this test.
  - `crontab:x::` and `Debian-exim:x::` differ from `*` entries and are likely intentional fixture detail.
- **Dependencies**:
  - Names must match `group`.
  - Placeholder token likely consumed by test harness logic for expected-value matching.
- **Integration role**:
  - Encodes expected group-password side effects when `chgpasswd --crypt-method MD5` is exercised.
- **Risks**:
  - If harness substitution/matching semantics change, `@PASS_MD5 test@` can become brittle.
  - Divergence from `group` ordering/names can break parser or comparison steps.
- **Study notes**:
  - Locate where `@PASS_MD5 ...@` tokens are interpreted in the test framework to confirm exact assertion semantics.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/08_chgpasswd--crypt-method-MD5/passwd`
- **Purpose**: `/etc/passwd` fixture for account identity and UID/GID mapping during the test.
- **Important symbols/config**:
  - Password field is `x` for all entries (shadowed passwords expected in `shadow`).
  - Includes typical system/service users and `Debian-exim` with `/bin/false`.
  - UID/GID map must correspond to `group`.
- **Dependencies**:
  - Tight coupling to `shadow` (same usernames) and `group` (primary GIDs).
- **Integration role**:
  - Supplies account metadata so `chgpasswd`/related tools can resolve users and write shadow data deterministically.
- **Risks**:
  - Username set mismatch with `shadow` causes test failures unrelated to crypt method logic.
  - UID/GID mismatches can produce misleading failures.
- **Study notes**:
  - Verify which user(s) this specific test mutates; most entries are likely inert scaffolding.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_DES/08_chgpasswd--crypt-method-MD5/shadow`
- **Purpose**: `/etc/shadow` fixture containing actual password hashes/aging fields for the test.
- **Important symbols/config**:
  - `root` has an MD5-style hash (`$1$...`), consistent with MD5 crypt marker.
  - Most other accounts are `*` (no login password), `Debian-exim` is `!` (locked).
  - Aging fields are populated (`lastchg`, `min`, `max`, `warn`) with consistent defaults.
- **Dependencies**:
  - Usernames must match `passwd`.
  - Hash format expectations likely cross-checked with `chgpasswd --crypt-method MD5` behavior and login.defs defaults for this scenario.
- **Integration role**:
  - Primary verification surface for whether crypt method selection produced expected hash format/state.
- **Risks**:
  - Hard-coded hash and day counts can be fragile if tests assume specific clock/epoch behavior.
  - Confusing `*` vs `!` semantics can mask lock-state regressions.
- **Study notes**:
  - Track whether the test validates full hash values or just prefix/algorithm class (`$1$`), which affects brittleness.

