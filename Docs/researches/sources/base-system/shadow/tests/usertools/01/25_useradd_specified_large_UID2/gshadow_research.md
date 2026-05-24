# Research: sources/base-system/shadow/tests/usertools/01/25_useradd_specified_large_UID2/gshadow

Source group: `group-007304-24aa68c5c986`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/01/25_useradd_specified_large_UID2/group`

**Purpose**
- Fixture `group` database for a `useradd` test case targeting a very large UID scenario (`...large_UID2`).
- Establishes baseline groups and includes `test1:x:1000:` to represent `test1`’s primary group by GID.

**Important symbols / configuration**
- Canonical system groups (`root`, `daemon`, `nogroup`, etc.) with expected low/system GIDs.
- `test1` group exists with GID `1000`; no members listed in group-member field.
- No anomalous GID values here; edge condition is in UID (in `passwd`), not GID.

**Dependencies**
- Must align with `passwd` entry where `test1` has primary GID `1000`.
- Paired with `gshadow` for group security metadata consistency.

**Integration role**
- Used by shadow test harness as input/expected NSS-style group state after creating `test1` with explicit large UID.

**Risks**
- If `test1` GID mismatches `passwd`, test may fail for the wrong reason (group linkage vs UID handling).
- Any ordering/format deviations can cause parser-sensitive test failures unrelated to core behavior.

**Study notes**
- Distinguish UID edge testing from group handling: this file confirms normal group allocation while UID stress is elsewhere.

---

## FILE: `sources/base-system/shadow/tests/usertools/01/25_useradd_specified_large_UID2/gshadow`

**Purpose**
- Companion secure group database fixture matching `group` for the same test case.

**Important symbols / configuration**
- Most entries are locked (`*`) administrative placeholders.
- `crontab` and `Debian-exim` use `x` marker patterns seen in Debian-style fixtures.
- `test1:!::` indicates locked group password for the newly created group.

**Dependencies**
- Entry names and ordering should correspond to `group`.
- `test1` must exist here because `test1` exists in `group` and as a user in `passwd`.

**Integration role**
- Validates that `useradd`-driven account/group creation keeps `gshadow` in sync, even when UID is near numeric boundary.

**Risks**
- Inconsistency with `group` can create false negatives around group DB synchronization.
- Parser behavior around `*` vs `x` vs `!` markers may differ if test assumptions are distro-specific.

**Study notes**
- For this case, `gshadow` is mostly a structural consistency check, not the primary large-UID assertion target.

---

## FILE: `sources/base-system/shadow/tests/usertools/01/25_useradd_specified_large_UID2/passwd`

**Purpose**
- Core fixture showing `useradd` result for explicit large UID assignment.

**Important symbols / configuration**
- `test1:x:4294967294:1000::/home/test1:/bin/sh`
- UID `4294967294` (`2^32 - 2`) is the boundary-like value under test.
- Primary GID `1000` ties to `group`/`gshadow` `test1` entries.
- Shell/home fields are conventional (`/home/test1`, `/bin/sh`), reducing confounding variables.

**Dependencies**
- Depends on `group` GID mapping (`1000`).
- Password status and aging behavior deferred to `shadow`.

**Integration role**
- Primary artifact for verifying that `useradd` accepts and writes very large numeric UIDs correctly in passwd format.

**Risks**
- Potential signed/unsigned overflow bugs in tools reading/parsing UID.
- Confusion with reserved max values (`4294967295`) vs allowed high values (`4294967294`).
- Cross-platform libc/NSS assumptions may affect interpretation of extreme UID values.

**Study notes**
- This line is the key assertion point of the whole test directory; other files mostly validate consistency around it.

---

## FILE: `sources/base-system/shadow/tests/usertools/01/25_useradd_specified_large_UID2/shadow`

**Purpose**
- Secure password/aging fixture corresponding to `passwd`, including newly added `test1`.

**Important symbols / configuration**
- `test1:!:@TODAY@:0:99999:7:::`
- `!` means password locked/unset by default user creation path.
- `@TODAY@` is a test-time token placeholder for last password change date substitution.

**Dependencies**
- Must align with `passwd` usernames exactly (`test1` present in both).
- Relies on harness/template preprocessing that replaces `@TODAY@` with current day count.

**Integration role**
- Confirms that large UID creation does not break normal shadow entry creation and date initialization.

**Risks**
- If `@TODAY@` substitution fails, test fails due to harness templating, not account logic.
- Date-based expectations can be flaky if timezone/day-boundary handling in harness is inconsistent.

**Study notes**
- Presence of tokenized date suggests this fixture is partly dynamic; when debugging, verify expansion stage before blaming `useradd` logic.

