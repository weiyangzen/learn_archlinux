# Research: sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config/etc/gshadow

Source group: `group-004857-e59bbf83cf5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config/etc/group)
- Purpose: Baseline `/etc/group` dataset for a `grpck` test case; defines canonical group entries that `gshadow` should mirror.
- Important symbols/configuration: Standard 4-field `group` format `name:passwd:gid:members`; includes many system groups plus `foo:x:1000:` as the non-system case.
- Dependencies: Cross-checked by `grpck` against `/etc/gshadow`; indirectly related to `/etc/passwd` for user/group consistency checks.
- Integration role: Acts as the authoritative group list; this file likely drives whether missing/incomplete `gshadow` entries are detected and repaired.
- Risks: If group name/GID sets diverge from `gshadow`, tests may fail for the wrong reason (mismatch instead of “missing field” handling). Empty member lists are intentional and should not be misread as malformed.
- Study notes: Focus on `foo` existing here with a complete 4th field (empty members), which contrasts with its malformed counterpart in `gshadow`.

## [sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config/etc/gshadow)
- Purpose: Test-target `/etc/gshadow` input containing a deliberate structural defect for `grpck` correction behavior.
- Important symbols/configuration: Expected 4-field `gshadow` format `name:passwd:admins:members`; most lines are valid (`*::` or `x::` style), but `foo:*:` has only 3 fields (missing final members field).
- Dependencies: Must correspond entry-for-entry with `/etc/group`; validated by `grpck` parser/repair logic.
- Integration role: Core fault injection for this scenario (`07_grpck_missing_field_gshadow_add`): verifies that `grpck` can add/normalize a missing trailing field.
- Risks: Parser differences around trailing delimiters can change behavior; some tools treat `foo:*:` leniently, others as malformed. Also mixed password markers (`*` vs `x`) may introduce unrelated warnings in stricter modes.
- Study notes: This file is the primary artifact to inspect for pre/post-fix behavior; check whether output becomes `foo:*::` and whether ordering is preserved.

## [sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config/etc/passwd)
- Purpose: Supporting account database used to provide realistic user/group context during checks.
- Important symbols/configuration: Standard 7-field passwd entries; includes `foo:x:1000:1000:::/bin/false` aligned with group `foo` GID 1000.
- Dependencies: Paired with `/etc/shadow`; may be consulted by account/group validation routines even if this test centers on `group/gshadow`.
- Integration role: Stabilizes fixture completeness so test failures are attributable to the intended gshadow field defect, not missing base account data.
- Risks: No explicit users listed in group member/admin fields, so user membership validation paths are mostly unexercised here.
- Study notes: Presence of `foo` in passwd plus group helps isolate the malformed `gshadow` line as the single targeted inconsistency.

## [sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/07_grpck_missing_field_gshadow_add/config/etc/shadow)
- Purpose: Companion credential-aging dataset for passwd entries in the test fixture.
- Important symbols/configuration: Standard 9-field shadow records; mostly locked/system passwords (`*`/`!`) with aging values, and matching entries for users including `foo`.
- Dependencies: Coupled to `/etc/passwd` by username; typically not the primary input for `grpck` but part of coherent NSS/auth fixture setup.
- Integration role: Prevents side effects from incomplete account files when the test harness executes account/group consistency tooling.
- Risks: If harness runs broader checks than expected, any passwd-shadow mismatch could mask the intended grpck behavior; current file appears aligned by usernames.
- Study notes: Treat as environmental support rather than fault source; the intentional defect is in `gshadow`, not here.

