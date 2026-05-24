# Research: sources/base-system/shadow/tests/cktools/grpck/16_grpck_duplicate_entry_group/config/etc/gshadow

Source group: `group-004883-bad53778885a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/16_grpck_duplicate_entry_group/config/etc/group)
- **Purpose**: Primary malformed fixture for `grpck` duplicate-entry validation.
- **Important symbols/config**: Standard `group` format `name:passwd:gid:members`. Two duplicate records exist for `foo` with same GID `1000` but different member lists (`daemon` vs `bin`).
- **Dependencies**: Member names depend on `passwd` user namespace (`daemon`, `bin` must exist there). Cross-file consistency expected with `gshadow`.
- **Integration role**: Core trigger for this test case (`16_grpck_duplicate_entry_group`), likely asserting detection/reporting of duplicate group definitions.
- **Risks**:  
  - Duplicate name/GID can cause ambiguous resolution (first-match vs last-match behavior).  
  - If test expects only one error type, additional consistency issues might affect output ordering.
- **Study notes**: This file carries the intentional fault; other files mostly stabilize surrounding account data.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/16_grpck_duplicate_entry_group/config/etc/gshadow)
- **Purpose**: Shadow-group companion file used by `grpck` for group security metadata checks.
- **Important symbols/config**: `gshadow` format `name:passwd:admins:members`; contains a single `foo:*::` entry (not duplicated).
- **Dependencies**: Must align by group name with `/etc/group`; password/admin/member fields are secondary here.
- **Integration role**: Provides baseline for cross-check logic while the duplicate condition is isolated to `/etc/group`.
- **Risks**:  
  - One `foo` in `gshadow` vs two in `group` may produce additional mismatch diagnostics depending on `grpck` implementation.  
  - Could make test output sensitive to check-order in tool versions.
- **Study notes**: Useful for understanding whether test targets strictly duplicate detection or broader group/gshadow reconciliation behavior.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/16_grpck_duplicate_entry_group/config/etc/passwd)
- **Purpose**: User database fixture to validate referenced usernames and default group relationships.
- **Important symbols/config**: Includes system users plus `foo:x:1000:1000`. Users `daemon` and `bin` exist, matching `foo` group member lists in `/etc/group`.
- **Dependencies**: Referenced by `grpck` when validating member existence and primary GID relationships.
- **Integration role**: Prevents unrelated “unknown member” failures so duplicate-group behavior remains the focal signal.
- **Risks**:  
  - If passwd/group linkage rules are strict, extra baseline inconsistencies could add noise.  
  - `foo` user with GID `1000` overlaps duplicated group definitions, amplifying ambiguity.
- **Study notes**: Fixture is intentionally realistic Debian-like account set to keep parser paths representative.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/cktools/grpck/16_grpck_duplicate_entry_group/config/etc/shadow)
- **Purpose**: Password-shadow companion for passwd completeness in test environment.
- **Important symbols/config**: Standard `shadow` fields (`login:hash:lastchg:min:max:warn:inactive:expire:flag`); includes entries for all passwd users, including `foo`.
- **Dependencies**: Tied to `/etc/passwd` usernames; typically not the direct focus of `grpck` but supports coherent account-state fixtures.
- **Integration role**: Reduces environmental invalidity so grpck behavior is attributable to group-file conditions.
- **Risks**: Minimal for this specific case; mainly potential side-effects if tooling performs broader account sanity checks.
- **Study notes**: Treat as supporting fixture, not fault source.

