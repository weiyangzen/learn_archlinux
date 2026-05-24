# Research: sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/config/etc/login.defs

Source group: `group-006012-790ba6fdcb5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `groupadd` test case (`01_groupadd_add_group`), representing pre-existing groups and GIDs.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `tty`, etc.) with low GIDs.
  - `users:x:100:` aligns with `GID_MIN 100` in `login.defs`.
  - High reserved group `nogroup:x:65534:`.
  - Existing non-core groups (`crontab:101`, `Debian-exim:102`) exercise nontrivial allocation space near lower dynamic IDs.
- **Dependencies**:
  - Must stay consistent with matching entries in `/etc/gshadow`.
  - Interacts with `groupadd` allocation policy driven by `/etc/login.defs` (`GID_MIN/GID_MAX`).
- **Integration role**: Source-of-truth group database the test mutates/reads when validating group creation behavior.
- **Risks**:
  - Duplicate or out-of-sync GID/name vs `gshadow` can cause false failures unrelated to `groupadd` logic.
  - Pre-populated IDs near 100+ can affect expected “next available GID” assertions.
- **Study notes**: Verify whether the test asserts exact assigned GID or only successful creation; this fixture can shift deterministic expectations.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture for `/etc/group`, storing admin/member/password fields for each group.
- **Important symbols/config**:
  - Most groups use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field, differing from the rest.
  - Empty admin/member lists for all entries.
- **Dependencies**:
  - Name-level parity with `/etc/group` is required.
  - Parsed by shadow-utils group management path alongside `/etc/group`.
- **Integration role**: Ensures `groupadd` test runs with realistic dual-file group state rather than `/etc/group` alone.
- **Risks**:
  - Missing corresponding `gshadow` entry after add operation may indicate partial update bugs.
  - Existing mixed password markers (`*` vs `x`) could expose parser/normalization edge cases.
- **Study notes**: Confirm test checks both files post-add; many bugs in group tools are cross-file consistency failures.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/config/etc/login.defs`
- **Purpose**: Policy fixture controlling UID/GID allocation and account defaults used by shadow tools during test execution.
- **Important symbols/config**:
  - `GID_MIN 100`, `GID_MAX 60000` directly govern automatic `groupadd` GID choice.
  - `UID_MIN 1000`, `UID_MAX 60000` present but secondary for this group-focused case.
  - Password aging defaults (`PASS_MAX_DAYS 99999`, etc.) and many login/PAM-related toggles included for realistic environment.
  - Debian-oriented comments indicate this mirrors distro-style defaults, not minimal synthetic config.
- **Dependencies**:
  - Consumed by `groupadd` and related shadow utilities.
  - Interacts with occupied IDs already present in `/etc/group`.
- **Integration role**: Defines allocator boundaries and behavior, making test outcomes deterministic when IDs are auto-selected.
- **Risks**:
  - If fixture parser behavior differs across shadow versions, same file may yield different runtime defaults.
  - Changing `GID_MIN/GID_MAX` silently alters expected test outputs.
- **Study notes**: For debugging GID mismatches, inspect this file first before assuming `groupadd` logic regression.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture providing user accounts and primary GID references.
- **Important symbols/config**:
  - System users mapped to matching low-number groups (`daemon`, `bin`, `mail`, etc.).
  - `nobody` uses `65534`, matching `nogroup` conventions.
  - `Debian-exim` user uses UID/GID `102`, aligned with corresponding group entry.
- **Dependencies**:
  - Coupled to `/etc/group` via primary GID field.
  - Must align with `/etc/shadow` username set.
- **Integration role**: Supplies realistic account context so group operations run against coherent NSS-style fileset.
- **Risks**:
  - User primary GID pointing to missing group would create environmental breakage that can mask `groupadd` behavior.
  - Divergence from `/etc/shadow` user list can trigger unrelated account validation errors.
- **Study notes**: Even for group-only tests, passwd/group coherence is important because toolchains may validate account/group databases together.

## FILE: `sources/base-system/shadow/tests/grouptools/groupadd/01_groupadd_add_group/config/etc/shadow`
- **Purpose**: Password-shadow fixture paired with `/etc/passwd`, completing account database realism.
- **Important symbols/config**:
  - `root` has a hash value; most service accounts are `*` (locked), `Debian-exim` is `!` (disabled).
  - Aging fields broadly uniform (`:0:99999:7:::` pattern), matching `login.defs` defaults.
- **Dependencies**:
  - One-to-one username alignment with `/etc/passwd`.
  - Read by shadow-aware account tooling during environment setup/validation.
- **Integration role**: Prevents side effects from missing shadow data when invoking shadow-utils in tests, even if target is `groupadd`.
- **Risks**:
  - Inconsistent passwd/shadow membership can cause failures before group logic executes.
  - Hash/lock marker format differences across platforms may affect strict parsers.
- **Study notes**: Treat as supporting fixture integrity; if `groupadd` test fails unexpectedly early, verify account DB consistency across passwd/shadow first.

