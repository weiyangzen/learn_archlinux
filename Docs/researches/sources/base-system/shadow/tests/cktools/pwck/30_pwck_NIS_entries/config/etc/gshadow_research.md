# Research: sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/config/etc/gshadow

Source group: `group-005020-a21e0c49cdf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/config/etc/group`
- Purpose: Baseline `/etc/group` fixture for the `pwck` NIS-entry test case, providing mostly normal local groups plus a regular user group (`foo`).
- Important symbols/config:
- Standard 4-field group format: `name:passwd:gid:members`.
- Mostly locked group passwords via `x` placeholder (paired with `gshadow`).
- Includes `foo:x:1000:` to align with at least one `foo` account in `passwd`.
- Dependencies:
- Cross-file consistency with `gshadow` group names.
- Indirect relation to `passwd` primary GIDs (e.g., `foo` uses GID 1000).
- Integration role:
- Acts as “clean” control data so NIS-specific edge behavior is isolated primarily to `passwd`/`shadow`.
- Risks:
- If `pwck` in this harness also validates gid/name relationships deeply, duplicate user names in `passwd` could create ambiguous expectations against this single `foo` group entry.
- Study notes:
- No NIS `+`/`-` entries here; useful contrast versus `passwd`/`shadow` where NIS tokens are present.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/config/etc/gshadow`
- Purpose: Companion `/etc/gshadow` fixture matching groups from `group`.
- Important symbols/config:
- 4-field gshadow format: `name:passwd:admins:members`.
- Most entries use `*` (no group password login); selected entries (`crontab`, `Debian-exim`, `foo`) use `x`.
- Dependencies:
- Must stay name-synchronized with `/etc/group`; this file appears aligned one-to-one.
- Integration role:
- Ensures group-shadow layer is present/consistent while `pwck` test focuses on account/NIS semantics.
- Risks:
- Mixed `*` vs `x` password markers may trigger behavior differences in tools that validate policy strictly, though likely intentional fixture noise.
- Study notes:
- Again, no NIS `+`/`-` syntax; this helps isolate NIS parsing conditions to account databases.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/config/etc/passwd`
- Purpose: Core `pwck` test fixture containing both normal local users and explicit NIS inclusion/exclusion tokens.
- Important symbols/config:
- Standard entries plus NIS-style special lines:
- `+::::::` (include NIS passwd map defaults).
- `-bar::::::` (exclude NIS user `bar`).
- Duplicate local username `foo` appears twice:
- `foo:x:1000:1000::/home:/bin/sh`
- `foo:x:1001:1000::/home:/bin/sh`
- Dependencies:
- `pwck` cross-checks with `shadow` for account presence/uniqueness.
- Primary GIDs should exist in `group` (GID 1000 does).
- Integration role:
- Primary trigger surface for `30_pwck_NIS_entries`; tests parser/validator behavior around `+`/`-` entries mixed with local records.
- Risks:
- Duplicate login name (`foo`) is a strong error condition in many checkers.
- NIS tokens can bypass normal field expectations and may expose parser edge cases.
- Study notes:
- This fixture intentionally combines NIS meta-entries and duplicate local names, likely to verify ordering and diagnostic precedence.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/30_pwck_NIS_entries/config/etc/shadow`
- Purpose: Shadow counterpart to the passwd fixture, including NIS markers and a deliberate duplicate account entry.
- Important symbols/config:
- Contains NIS-style shadow meta-lines:
- `+::::::::`
- `-bar::::::::`
- Contains duplicate `Debian-exim` shadow entries (same name repeated twice).
- `foo:!:` uses locked password marker.
- Dependencies:
- Must map to `passwd` usernames for `pwck` consistency checks.
- Interacts with duplicate/local-vs-NIS logic from `passwd`.
- Integration role:
- Exercises shadow-side handling of NIS tokens and duplicate principals in `pwck`.
- Risks:
- Duplicate `Debian-exim` is a likely hard validation finding.
- `passwd` has duplicate `foo`, while `shadow` has one `foo`; mismatch scenarios may produce multiple diagnostics.
- Study notes:
- Combined anomalies (NIS entries + duplicates + cross-file cardinality mismatch potential) suggest this fixture is designed to test robust error reporting rather than successful validation.

