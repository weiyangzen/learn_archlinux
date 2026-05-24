# Research: sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/data/gshadow

Source group: `group-007936-007e59771a97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/data/group`

**Purpose**
- Static `/etc/group` fixture for a `useradd` test case (directory name suggests a “no shadow file” path with `-e -1 -f -1` options under test).

**Important symbols / configuration**
- Standard Debian-like system groups with fixed low GIDs (`root:0`, `sudo:27`, `users:100`, `nogroup:65534`).
- Test-specific regular group: `foo:x:1000:`.
- Group passwords are represented by `x` (expecting secure group data in `gshadow`).

**Dependencies**
- Must stay aligned with `gshadow` group names and ordering expectations.
- Ties to `passwd` via primary GIDs (notably `foo` user/group at ID `1000`).

**Integration role**
- Provides baseline group database state before `useradd` runs.
- Lets the test verify how account creation/update behaves when shadow-account files are missing but group DBs exist.

**Risks**
- Fixture is distro-flavored; changes in expected default groups can make tests brittle.
- Any mismatch with `gshadow` (missing/extra group) can fail for reasons unrelated to the target behavior.

**Study notes**
- Key check point: `foo` pre-exists as group `1000`, so tests likely validate handling of preexisting IDs/names.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/data/gshadow`

**Purpose**
- Companion `/etc/gshadow` fixture for the same `useradd` scenario.

**Important symbols / configuration**
- Format: `group:password:admins:members`.
- Most entries use `*` (locked/no usable group password).
- `crontab` and `Debian-exim` use `x`; `foo` uses `!` (locked marker).
- Admin/member fields are empty across entries (`::`).

**Dependencies**
- One-to-one name correspondence with `group` is expected.
- `group` password marker `x` implies secure data here; inconsistency would break realistic semantics.

**Integration role**
- Ensures group-shadow data is present even when user shadow data is absent (as implied by test name).
- Supports validation that `useradd` does not incorrectly depend on `/etc/shadow` for group metadata handling.

**Risks**
- Special markers (`*`, `x`, `!`) are subtle; parser differences can cause false negatives.
- Empty admin/member lists mean this fixture does not cover supplementary membership edge cases.

**Study notes**
- Useful to compare how test harness treats `x` vs `*` vs `!` during user creation side effects.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/60_useradd-e-1-f-1_no_shadow_file/data/passwd`

**Purpose**
- Static `/etc/passwd` fixture defining existing accounts before running `useradd`.

**Important symbols / configuration**
- Canonical system users plus:
  - `Debian-exim:x:102:102::/var/spool/exim4:/bin/false`
  - `foo:!:1000:1000::/tmp/foo:/bin/foobar`
- `foo` has:
  - UID/GID `1000` matching `group`’s `foo`
  - password field `!` (locked/non-login)
  - nonstandard shell `/bin/foobar` (likely intentional fixture artifact).

**Dependencies**
- Depends on `group` for valid primary GID mappings.
- In this work item, no `/etc/shadow` fixture is provided; locked password marker in `passwd` becomes more significant.

**Integration role**
- Establishes preexisting user namespace and IDs so `useradd` behavior can be validated against collisions/default allocation rules.
- Supports testing fallback behavior when shadow-account backend is absent.

**Risks**
- Nonexistent shell/home conventions may be harmless in unit tests but can confuse interpretation if test unexpectedly executes shell-dependent logic.
- Presence of preexisting UID/GID `1000` can make unrelated user-creation assertions fail if not accounted for.

**Study notes**
- Given the case name includes `no_shadow_file`, focus review on how account aging/expiry defaults are represented without `/etc/shadow` writes.

