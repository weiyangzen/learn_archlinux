# Research: sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/data/gshadow

Source group: `group-007944-00bbf5d4992e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/data/group`
- **Purpose:** Baseline `/etc/group` fixture for the `useradd` test case `62_useradd-p`, used to validate group database behavior before/after user creation/update.
- **Important symbols/config:** Standard system groups plus test-specific entry `foo:x:1000:`. GID alignment is notable: `foo` group uses GID `1000`, matching test user identity in other fixtures.
- **Dependencies:** Parsed together with `gshadow` (group security metadata) and cross-checked against `passwd` primary GIDs.
- **Integration role:** Provides the pre-test group namespace and expected preexisting `foo` group so `useradd` logic can be tested without auto-creating a conflicting group.
- **Risks:** Hardcoded distro-like IDs can make tests brittle if assumptions about reserved IDs differ; any mismatch with `passwd`/`gshadow` can cause false failures.
- **Study notes:** Validate field format `name:passwd:GID:members` and consistency of `foo`/`1000` across all account DB fixtures.

## `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/data/gshadow`
- **Purpose:** Baseline `/etc/gshadow` fixture paired with `group`, defining secure group-password/admin/member metadata.
- **Important symbols/config:** Most entries use `*` (no valid group password), while `foo:!::` indicates locked/disabled group password. `crontab:x::` and `Debian-exim:x::` preserve explicit non-`*` states for parser/behavior coverage.
- **Dependencies:** Must stay line-for-line coherent with `group` entries (same group names), and is consumed by shadow utilities when group security state is evaluated.
- **Integration role:** Ensures the test environment includes realistic group-shadow states while focusing the case on `useradd -p` behavior rather than group-auth edge creation.
- **Risks:** Divergence from `group` entry set can trigger database consistency errors; uncommon password markers (`x`, `!`, `*`) can be interpreted differently by implementations if parsing regresses.
- **Study notes:** Check whether the harness verifies strict equality or semantic behavior for group password lock markers.

## `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/data/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture for account identity metadata in the `useradd -p` scenario.
- **Important symbols/config:** Contains existing test user `foo:x:1000:1000::/tmp/foo:/bin/foobar`. Placeholder `x` in password field indicates shadowed auth data lives in `shadow`.
- **Dependencies:** Must align with `shadow` on usernames and with `group` on primary GID values; useradd/usermod tools read/write these in tandem.
- **Integration role:** Supplies account namespace and an existing `foo` principal likely targeted by this test’s password-related assertions.
- **Risks:** Nonstandard shell (`/bin/foobar`) and synthetic home may expose environment-sensitive behavior if tools validate paths; UID/GID collisions may affect unrelated test logic if reused.
- **Study notes:** Confirm whether test `62_useradd-p` expects update of existing `foo` vs creation flow; this fixture strongly suggests preexisting-user handling.

## `sources/base-system/shadow/tests/usertools/useradd/62_useradd-p/data/shadow`
- **Purpose:** Baseline `/etc/shadow` fixture containing password hashes/locks and aging fields for password-option testing.
- **Important symbols/config:** Critical line: `foo:fooPass:@TODAY@:0:99999:7:12:13849:`. `@TODAY@` is a harness token likely replaced with current day count at runtime. Other users mostly `*` (disabled) or `!` (locked), with root using a hash string.
- **Dependencies:** Coupled to `passwd` by username set and to test harness substitution logic for `@TODAY@`.
- **Integration role:** Core data for validating `-p` behavior because `-p` affects the shadow password field directly; this fixture encodes expected starting state and aging semantics.
- **Risks:** If `@TODAY@` substitution fails, tests become date-fragile; using a plain token like `fooPass` (not hash-looking) may rely on implementation detail that `-p` stores provided text verbatim.
- **Study notes:** Focus on shadow field positions (password, lastchg, min, max, warn, inactive, expire). Verify whether assertions are textual equality or policy-driven (hash format checks).

