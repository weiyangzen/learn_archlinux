# Research: sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/data/passwd

Source group: `group-007693-35f5104b16b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/data/passwd`

- **Purpose**: Seed `passwd` fixture for a `chpasswd` test case where at least one account (`lp`) does **not** use shadow (`x`) and instead stores a hash directly in field 2.
- **Important symbols/configuration**:
  - Standard 7-field `/etc/passwd` records.
  - Most users have `x` in password field, implying shadow-backed auth.
  - `lp` has `@PASS_DES test2@` in password field (template token for a DES hash), marking it as non-shadow-backed in this fixture.
- **Dependencies**:
  - Paired with the sibling `shadow` fixture in this same test directory.
  - Token substitution mechanism in the Shadow test harness (`@PASS_DES ...@` macros).
- **Integration role in test**:
  - Creates the mismatch condition: user present in `passwd` but absent from `shadow` (`lp`), which is the core setup for “no shadow entry” behavior in `chpasswd`.
- **Risks / edge conditions**:
  - Behavior under test can differ depending on whether tools choose passwd-vs-shadow update paths.
  - Template substitution failures would invalidate the scenario (raw `@...@` left unresolved).
- **Study notes**:
  - Focus on `lp` as the anomaly account.
  - Compare expected post-run state for `lp` in both `passwd` and `shadow` outputs when reading the test driver.

### `sources/base-system/shadow/tests/usertools/chpasswd/04_chpasswd_no_shadow_entry/data/shadow`

- **Purpose**: Seed `shadow` fixture intentionally missing an entry for `lp`, to exercise `chpasswd` handling of a user without a shadow record.
- **Important symbols/configuration**:
  - Standard 9-field `/etc/shadow` records with aging values (`lastchg:min:max:warn` etc.).
  - `root` has a fixed md5-style hash; many system users are locked with `*` or `!`.
  - `nobody` uses template tokens `@PASS_DES test@` and `@TODAY@` (dynamic hash/date injection by harness).
  - **No `lp` line exists**, which is the key condition.
- **Dependencies**:
  - Must stay consistent with `passwd` fixture user list except for intentional `lp` omission.
  - Uses the same test token-expansion pipeline (`@PASS_DES ...@`, `@TODAY@`).
- **Integration role in test**:
  - Forces `chpasswd` to encounter a passwd account lacking shadow backing, validating error/repair/compat logic for this condition.
- **Risks / edge conditions**:
  - Date/token substitution affects determinism if harness is misconfigured.
  - Any accidental addition of `lp` to this file would nullify the target scenario.
- **Study notes**:
  - Track assertions around missing-shadow-entry handling, not generic password updates.
  - Verify whether the test expects failure, warning, or fallback update path for `lp`.

