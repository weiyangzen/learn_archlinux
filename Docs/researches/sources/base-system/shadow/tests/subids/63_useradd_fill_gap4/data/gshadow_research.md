# Research: sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/data/gshadow

Source group: `group-007229-0f2a31bce43d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/data/group`
- **Purpose:** Fixture for `/etc/group` state used by a `useradd` subid allocation test (`fill_gap4`).
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; `nogroup` at GID `65534`; mostly low/system GIDs.
- **Dependencies:** Must stay consistent with `passwd` (primary GIDs) and `gshadow` (same group names).
- **Integration role:** Provides group namespace baseline so the test focuses on subordinate ID behavior, not group creation edge cases.
- **Risks:** Any mismatch with `gshadow` or `passwd` can fail earlier than subid logic and mask the intended assertion.
- **Study notes:** `foo` already exists as a normal group, so test likely exercises subid assignment for an existing account context.

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/data/gshadow`
- **Purpose:** Fixture for `/etc/gshadow` companion to the `group` file.
- **Important symbols/config:** Most entries are `*` (no usable group password), `foo:!::` is explicitly locked; `crontab`/`Debian-exim` use `x`.
- **Dependencies:** One-to-one name alignment with `group`.
- **Integration role:** Ensures shadow-group consistency while subid logic is tested.
- **Risks:** Divergence from `group` may trigger consistency errors unrelated to subuid/subgid allocation.
- **Study notes:** Security marker variety (`*`, `!`, `x`) is present, but no member/admin lists are populated.

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/data/passwd`
- **Purpose:** Fixture for `/etc/passwd` account state.
- **Important symbols/config:** `foo:x:1000:1000::/tmp/foo:/bin/foobar`; mostly Debian-like system accounts; `nobody` UID/GID `65534`.
- **Dependencies:** `foo` should match `group` GID `1000`; usernames must align with `shadow`.
- **Integration role:** Establishes that `foo` account exists before subordinate ID updates are validated.
- **Risks:** Nonstandard shell (`/bin/foobar`) could break tools if shell validation is enabled in other tests.
- **Study notes:** Presence of `foo` here indicates this case is not pure “new user from empty db”; it likely validates subid range placement behavior.

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/data/shadow`
- **Purpose:** Fixture for `/etc/shadow` authentication/aging state.
- **Important symbols/config:** `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` placeholder for deterministic test-time substitution.
- **Dependencies:** User list must align with `passwd`; test harness must replace `@TODAY@`.
- **Integration role:** Keeps account-aging fields valid while subid logic runs; avoids unrelated auth-state failures.
- **Risks:** If placeholder substitution fails, comparisons become date-dependent or invalid.
- **Study notes:** Most system users are locked (`*`), `root` has empty hash; `foo` is locked (`!`) with explicit aging fields.

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/data/subgid`
- **Purpose:** Fixture for `/etc/subgid` subordinate group ID allocations.
- **Important symbols/config:**  
  - `root:100000:599990001`  
  - `foo:600090001:10000`
- **Dependencies:** Parsed by subid allocation logic used by `useradd`; conceptually paired with `subuid`.
- **Integration role:** Defines subordinate GID ranges with `foo` placed immediately after root’s large range.
- **Risks:** Very large counts stress integer/range math; off-by-one errors are easy in end-range calculations.
- **Study notes:** No obvious gap in the shown `subgid` sequence, suggesting the “fill gap” focus is likely in `subuid`.

### FILE: `sources/base-system/shadow/tests/subids/63_useradd_fill_gap4/data/subuid`
- **Purpose:** Fixture for `/etc/subuid` subordinate user ID allocations; likely the core of `fill_gap4`.
- **Important symbols/config:**  
  - `root:100000:599990001`  
  - `root:600100001:10000`  
  - `foo:600090001:10000` (after comment `# This is after max`)
- **Dependencies:** Consumed by subuid parser/allocation algorithm; compared against expected ordering/placement rules.
- **Integration role:** Encodes a **gap scenario** between root ranges where `foo` can fit (`600090001..600100000`).
- **Risks:**  
  - Multiple ranges for same owner (`root`) require correct merge/sort semantics.  
  - Comment handling must not affect parsing.  
  - File order vs numeric order can expose sorting assumptions.
- **Study notes:** This data appears designed to verify that allocation logic fills an internal numeric gap rather than appending strictly after the highest range.

