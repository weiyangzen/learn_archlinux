# Research: sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/config/etc/gshadow

Source group: `group-006398-86886ce1d82f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/config/etc/group`
- **Purpose:** Group database fixture for a `faillog` test case (`-r -a -u` with a “range removed user” scenario).
- **Important symbols/configuration:**  
  - Standard system groups (`root`, `daemon`, `adm`, etc.) plus local `foo:x:1000:`.  
  - Membership edges include `foo` in several supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must stay consistent with `passwd` (primary GIDs) and `gshadow` (same group names and membership/admin fields).
- **Integration role:** Provides group resolution context while `faillog` processes users by UID range and account presence.
- **Risks:**  
  - `passwd` includes users with primary GIDs `1001/1002` (`bar`, `baz`) but no corresponding named groups here; this mismatch is likely intentional for test coverage but can mask assumptions in tools expecting strict group completeness.  
  - Membership drift between `group` and `gshadow` can create ambiguous expected behavior.
- **Study notes:** Focus on how test harness treats users whose account/group metadata is partially present vs fully mapped.

### `sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/config/etc/gshadow`
- **Purpose:** Shadow group fixture paired with `group`, used to validate behavior under realistic secure-group metadata.
- **Important symbols/configuration:**  
  - Same group namespace as `group`; password/admin/member fields vary (`*`, `x`, explicit member/admin entries).  
  - Notable entries: `crontab:x::`, `Debian-exim:x::`, and groups where `foo` appears as admin/member.
- **Dependencies:** Must align with `group` names and effective membership semantics; consumed by shadow-utils account/group parsing.
- **Integration role:** Ensures test covers code paths that may read secure group metadata, not only plain `/etc/group`.
- **Risks:**  
  - Divergence from `group` can produce fixture ambiguity if tooling consults one source preferentially.  
  - Special password markers (`*`, `x`) can affect interpretation if parser behavior changes.
- **Study notes:** Compare `group` vs `gshadow` line-by-line when debugging failures involving membership or account lookup side effects.

### `sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/config/etc/passwd`
- **Purpose:** Core account fixture for UID-range testing of `faillog` removal/reset operations.
- **Important symbols/configuration:**  
  - Users in target UID area: `foo`(1000), `bar`(1001), `baz`(1002).  
  - System/service users present for baseline realism.  
  - Shell/login diversity (`/bin/sh`, `/bin/false`) and standard `nobody` sentinel (65534).
- **Dependencies:** Joined with `shadow` by username and with `group` via primary GID values.
- **Integration role:** Defines which users exist when `faillog -u <range>` resolves account names/UIDs; key to “removed user in range” behavior modeling.
- **Risks:**  
  - Primary GIDs for `bar`/`baz` lack matching group names in `group`; if code assumes full NSS coherence, outcomes may differ.  
  - Service/non-login accounts in same file can accidentally enter range-based logic if filters are UID-only.
- **Study notes:** Validate test expectations around UID selection boundaries and handling of accounts that may be absent from other auth DBs.

### `sources/base-system/shadow/tests/log/faillog/27_faillog-r-a-u_range_removed_user/config/etc/shadow`
- **Purpose:** Password-aging/auth-state fixture matching `passwd` users for the same `faillog` scenario.
- **Important symbols/configuration:**  
  - Mixed password states: locked (`!`), disabled (`*`), and simple test passwords (`foo:a`, `baz:b`).  
  - Aging fields mostly uniform (`12977:0:99999:7`), with root distinct hash/date.
- **Dependencies:** One-to-one username mapping with `passwd`; parser behavior depends on shadow field semantics.
- **Integration role:** Supplies complete account metadata so tests run against realistic passwd+shadow pairing while focusing on faillog record operations.
- **Risks:**  
  - If username sets diverge from `passwd`, user-resolution failures can look like faillog bugs.  
  - Literal weak passwords are fine for fixtures but should never leak into non-test artifacts.
- **Study notes:** In failures, first confirm username parity and state-marker handling (`!`, `*`, hash/plain test strings) before investigating faillog logic.

