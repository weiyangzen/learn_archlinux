# Research: sources/base-system/shadow/tests/log/faillog/18_faillog-t_invalid/config/etc/gshadow

Source group: `group-006363-a24f1f43dbe5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/18_faillog-t_invalid/config/etc/group`
- **Purpose:** Group database fixture for a `shadow` test case named `18_faillog-t_invalid`; appears crafted to include edge/invalid account-state combinations.
- **Important symbols/config:** Standard `name:x:GID:members` entries, including system groups (`root`, `daemon`, etc.), user group `foo:x:1000:`, and mixed supplemental memberships (`adm`, `lp`, `users` include `foo`/`root`).
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and with `/etc/gshadow` group definitions.
- **Integration role:** Provides group resolution context when test binaries/tools evaluate account/group consistency during faillog-related invalid-input handling.
- **Risks/invalid traits visible here:** `/etc/passwd` users `bar` (GID 1001) and `baz` (GID 1002) have no matching group entries here; this is a direct referential-integrity fault likely intentional for negative testing.
- **Study notes:** Compare with `gshadow` for member/admin mismatches (`tty`, `users`) and check how validation tools report missing primary groups versus mere membership drift.

### `sources/base-system/shadow/tests/log/faillog/18_faillog-t_invalid/config/etc/gshadow`
- **Purpose:** Secure group-shadow fixture paired with `/etc/group`, likely used to test behavior when group metadata is inconsistent.
- **Important symbols/config:** `group:passwd:admins:members` format; mostly `*`-locked password fields, with `crontab:x::` and `Debian-exim:x::` as notable variants.
- **Dependencies:** Cross-file consistency with `/etc/group` is expected by shadow/group management tools.
- **Integration role:** Supplies admin/member authoritative data for group-aware checks in the invalid faillog test scenario.
- **Risks/invalid traits visible here:** `tty` lists `foo` as admin/member despite no `foo` member in `/etc/group`; `users` has empty member list while `/etc/group` lists `foo`. These mismatches are likely deliberate corruption cases.
- **Study notes:** Useful for studying how parsers prioritize `/etc/group` vs `/etc/gshadow` membership and what diagnostics are emitted for divergence.

### `sources/base-system/shadow/tests/log/faillog/18_faillog-t_invalid/config/etc/passwd`
- **Purpose:** Account identity fixture for the invalid test case, including system users and regular users (`foo`, `bar`, `baz`).
- **Important symbols/config:** `name:x:UID:GID:gecos:home:shell`; notable accounts include `foo:1000:1000`, `bar:1001:1001`, `baz:1002:1002`, plus service accounts and `nobody:65534:65534`.
- **Dependencies:** Must map to `/etc/group` for primary GIDs and to `/etc/shadow` for password/aging state.
- **Integration role:** Drives user lookup, UID/GID mapping, and login-account validity checks in the test environment.
- **Risks/invalid traits visible here:** Primary GIDs 1001/1002 (`bar`, `baz`) are unresolved in provided `/etc/group`; this can trigger account-check failures or undefined behavior in strict validation paths.
- **Study notes:** Examine how faillog-related tooling handles users with structurally valid passwd rows but missing primary group definitions.

### `sources/base-system/shadow/tests/log/faillog/18_faillog-t_invalid/config/etc/shadow`
- **Purpose:** Authentication/aging fixture paired with `/etc/passwd` for invalid-case testing.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an actual hash (`$1$...`), many system users are `*` (non-login), and `bar`/`Debian-exim`/`foo`/`baz` use `!` (locked).
- **Dependencies:** Username set must match `/etc/passwd`; semantics depend on shadow-aware auth/account tools.
- **Integration role:** Provides lock/password state used when test logic evaluates login/account failure paths.
- **Risks/invalid traits visible here:** Mixed lock conventions (`*` vs `!`) plus unresolved passwd primary groups create compound-invalid states that may expose parser/validator edge handling.
- **Study notes:** Good target for checking whether failures are attributed to auth lock state, identity database inconsistency, or both, and in what order tools short-circuit.

