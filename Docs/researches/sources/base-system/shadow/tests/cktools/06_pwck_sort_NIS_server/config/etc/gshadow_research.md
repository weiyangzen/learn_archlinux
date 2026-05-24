# Research: sources/base-system/shadow/tests/cktools/06_pwck_sort_NIS_server/config/etc/gshadow

Source group: `group-004843-30d5559fa8b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/06_pwck_sort_NIS_server/config/etc/group`

- **Purpose**: Test fixture for group database parsing/checking in `shadow` cktools (`pwck`/related checks) with NIS-style compatibility entries.
- **Important symbols/config**:
  - Standard local groups plus `foo:x:1000:`.
  - `users:x:100:foo` links user `foo` as a member.
  - Terminal NIS marker: `+:::` (include groups from NIS/YP).
- **Dependencies**:
  - Must be interpreted alongside `gshadow` (same group names) and `passwd` (user/group ID consistency).
  - NIS behavior depends on libc/NSS parsing rules used by test runtime.
- **Integration role**:
  - Provides group-side input for a scenario where local entries coexist with NIS inclusion, likely to validate ordering/sort handling and acceptance of `+` entries.
- **Risks/edge cases**:
  - `+:::` can change semantics in environments with active NIS; test assumptions rely on controlled NSS context.
  - Any mismatch with `gshadow` may trigger checker warnings.
- **Study notes**:
  - Entry order is not strictly numeric/lexicographic, useful for sort/check behavior validation.

---

### `sources/base-system/shadow/tests/cktools/06_pwck_sort_NIS_server/config/etc/gshadow`

- **Purpose**: Shadowed group-password companion fixture for the same test case.
- **Important symbols/config**:
  - Mirrors local groups from `group`.
  - Mostly locked group passwords (`*`), with some `x` placeholders (`crontab`, `Debian-exim`).
  - Includes `+:::` NIS compatibility line.
- **Dependencies**:
  - Must stay aligned with `group` names for consistency checks.
- **Integration role**:
  - Enables cktools to validate `group`↔`gshadow` coherence while handling a NIS include token.
- **Risks/edge cases**:
  - `x` vs `*` values may be intentionally mixed to test parser tolerance.
  - Missing/extra entries versus `group` can produce expected checker diagnostics.
- **Study notes**:
  - Presence of `+:::` here confirms NIS handling is tested across both group files, not only `group`.

---

### `sources/base-system/shadow/tests/cktools/06_pwck_sort_NIS_server/config/etc/passwd`

- **Purpose**: Primary passwd fixture stressing `pwck` with unsorted users and NIS-style `+` entries.
- **Important symbols/config**:
  - Local users are intentionally not strictly ordered (`daemon`, `list`, `bin`, `root`, ...).
  - NIS directives:
    - `+miquels::::::` (pull/override specific NIS user).
    - `+:*:::::/etc/NoShell` (wildcard include with shell override).
  - Local account anomalies for testing:
    - `tester:*:299:10:...` uses locked password in `passwd`.
    - `miquels:1234567890123:101:10:...` has plaintext-like passwd field value.
- **Dependencies**:
  - Cross-check with `shadow` for shadowed password policy.
  - GID references tie to `group`.
- **Integration role**:
  - Core input for `pwck` sort/validation logic under mixed local+NIS semantics.
- **Risks/edge cases**:
  - `miquels` and `tester` are absent from `shadow`, likely intentional to trigger/validate warnings.
  - NIS `+` behavior can be NSS-environment sensitive.
- **Study notes**:
  - This file is the strongest signal that the case targets legacy NIS compatibility plus ordering robustness.

---

### `sources/base-system/shadow/tests/cktools/06_pwck_sort_NIS_server/config/etc/shadow`

- **Purpose**: Shadow password fixture paired with `passwd` for account integrity checks.
- **Important symbols/config**:
  - Typical locked/system entries (`*`) and disabled logins (`!` for `Debian-exim`, `foo`).
  - Root has a real hash.
  - Terminal NIS marker: `+::::::::`.
- **Dependencies**:
  - Must map to `passwd` usernames for `pwck` consistency checks.
- **Integration role**:
  - Supplies shadow-side data so test can verify parsing/sort/check behavior when NIS marker is present.
- **Risks/edge cases**:
  - Missing shadow entries for some `passwd` users (e.g., `tester`, `miquels`) likely intentional; may produce checker findings.
  - NIS marker handling may vary if test harness NSS config is not isolated.
- **Study notes**:
  - Combination of local shadow entries + `+` line mirrors legacy mixed-auth setups and is useful for regression testing parser/checker logic.

