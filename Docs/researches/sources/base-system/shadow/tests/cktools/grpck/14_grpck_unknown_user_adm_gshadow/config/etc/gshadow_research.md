# Research: sources/base-system/shadow/tests/cktools/grpck/14_grpck_unknown_user_adm_gshadow/config/etc/gshadow

Source group: `group-004877-ca40d2d25064`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/14_grpck_unknown_user_adm_gshadow/config/etc/group`
- **Purpose:** Baseline `/etc/group` dataset for a `grpck` test fixture.
- **Important symbols/config:** Standard `name:passwd:gid:members` records; key test row is `foo:x:1000:daemon,bin`.
- **Dependencies:** Member usernames should resolve via `/etc/passwd`; membership should align with `/etc/gshadow` for the same group.
- **Integration role:** Acts as the public group source that `grpck` cross-checks against `gshadow` and account names.
- **Risks surfaced by this fixture:** Potential drift vs `gshadow` membership for `foo` (group file lists only `daemon,bin`).
- **Study notes:** Most entries are Debian-like system groups to keep the fixture realistic while isolating anomalies to `foo`.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/14_grpck_unknown_user_adm_gshadow/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture (password/admin/member fields), likely the primary fault-injection file for this case.
- **Important symbols/config:** `foo:*:foo3,foo4:foo3,daemon,bin,foo2` is the critical row.
- **Dependencies:** Group names must exist in `/etc/group`; admin/member usernames should exist in `/etc/passwd`.
- **Integration role:** Provides the condition `grpck` is expected to detect: unknown users in admin/member lists (`foo2`, `foo3`, `foo4` are absent from passwd).
- **Risks surfaced by this fixture:** Stale/invalid delegated group admins or members; mismatch between group and gshadow membership sources.
- **Study notes:** Test name suggests focus on unknown **admin** users; this fixture also includes unknown users in the member field, so checks may produce multiple diagnostics.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/14_grpck_unknown_user_adm_gshadow/config/etc/passwd`
- **Purpose:** Account namespace used by `grpck` to validate referenced usernames.
- **Important symbols/config:** Contains `daemon`, `bin`, and `foo`; does **not** contain `foo2`, `foo3`, or `foo4`.
- **Dependencies:** Paired with `/etc/shadow` for password/aging data; referenced by `/etc/group` and `/etc/gshadow` for membership validation.
- **Integration role:** Authoritative user list that makes the gshadow `foo` admin/member anomalies detectable.
- **Risks surfaced by this fixture:** If passwd contents changed (e.g., adding foo2/foo3/foo4), this test would stop exercising the intended error path.
- **Study notes:** `foo` exists with non-login shell, supporting a controlled test account without enabling login behavior.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/14_grpck_unknown_user_adm_gshadow/config/etc/shadow`
- **Purpose:** Companion shadow database to keep fixture account files internally plausible.
- **Important symbols/config:** Standard shadow aging fields; many locked service accounts (`*`/`!`), including locked `foo`.
- **Dependencies:** Username set should match `/etc/passwd` one-to-one.
- **Integration role:** Likely not central to `grpck`’s specific unknown-group-user check, but supports full account-file consistency in the test environment.
- **Risks surfaced by this fixture:** Minimal for this specific case; main risk is accidental passwd/shadow user mismatch if edited independently.
- **Study notes:** Presence of complete shadow entries suggests this fixture can be reused by adjacent account-check tools, not only `grpck`.

