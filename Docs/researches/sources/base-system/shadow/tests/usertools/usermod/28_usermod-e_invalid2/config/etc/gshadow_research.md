# Research: sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/config/etc/gshadow

Source group: `group-008123-40dafa370c64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `usermod` negative test (`-e invalid2` case), defining primary and supplemental group topology before mutation attempts.
- **Important symbols/config**:
  - `foo` user appears in multiple supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`) and has its own primary group `foo:x:1000:`.
  - Standard system groups and Debian-style IDs are present, giving realistic parser/input coverage.
- **Dependencies**: Parsed with libc/NSS group APIs; consumed by Shadow `usermod`/group handling logic and test harness file overlays.
- **Integration role**: Acts as one half of group state consistency checks with `gshadow`.
- **Risks/edge signals**:
  - Supplemental membership density around `foo` makes regressions in membership rewrite logic easier to expose.
  - Any mismatch with `gshadow` can trigger test failures unrelated to `-e` date parsing.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/config/etc/gshadow`
- **Purpose**: Secure-group companion fixture to `/etc/group`, used to validate synchronized updates and parser behavior in test setup.
- **Important symbols/config**:
  - Uses mostly `*` locked passwords; some entries use `x` (`crontab`, `Debian-exim`), adding format variance.
  - `foo` appears as member/admin in selected groups (for example `fax:*:foo:foo`, `cdrom:*:foo:foo`, `tty:*::foo`).
- **Dependencies**: Shadow suite gshadow readers/writers (`usermod`, group membership update paths), and consistency checks against `/etc/group`.
- **Integration role**: Provides the secure-side membership/admin map expected to co-evolve with `/etc/group`.
- **Risks/edge signals**:
  - Not all memberships mirror `/etc/group` exactly (likely intentional fixture noise), which can mask root-cause when a test fails.
  - Mixed password marker styles (`*` vs `x`) may surface strict/legacy parsing differences.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/config/etc/passwd`
- **Purpose**: Account database fixture defining users, UIDs/GIDs, homes, and shells for the `usermod` scenario.
- **Important symbols/config**:
  - Target account likely `foo:x:1000:1000::/home/foo:/bin/false`.
  - Many system/service accounts (`daemon`, `www-data`, `Debian-exim`, etc.) provide realistic background.
  - `foo` primary GID `1000` aligns with `group` entry `foo:x:1000:`.
- **Dependencies**: Consumed by `usermod` account lookup and writeback routines; interacts with `/etc/shadow` by username key.
- **Integration role**: Defines canonical account identity and primary group mapping while `shadow` carries aging/expiry semantics.
- **Risks/edge signals**:
  - Service-style shells (`/bin/false`) can hide login-path assumptions if tests accidentally rely on interactive semantics.
  - Any UID/GID drift from `group` fixture will break update logic paths.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/28_usermod-e_invalid2/config/etc/shadow`
- **Purpose**: Password-aging/expiry fixture; central file for `usermod -e` behavior validation.
- **Important symbols/config**:
  - `foo:blahblah:12977:0:99999:7::2:` is the key line:
    - Expire field (`2`) indicates an extremely old absolute expiry day value.
    - Final reserved field present but empty.
  - Most system users are locked (`*`), `Debian-exim` uses `!`.
- **Dependencies**: Shadow aging parser/formatter, `usermod -e` date validation/conversion logic, and test assertions on unchanged/changed expiry.
- **Integration role**: Provides pre-state for negative expiry-input testing; likely used to verify rejection paths do not corrupt account aging fields.
- **Risks/edge signals**:
  - Non-hash password token for `foo` (`blahblah`) is test-fixture data; tools that enforce hash formats may behave differently.
  - Expiry edge value makes this file sensitive to off-by-one, epoch conversion, and invalid-date handling regressions.

**Study notes**
- This fixture set is intentionally realistic and slightly noisy; focus analysis on `foo` across all four files.
- For this work item, `shadow` is the most relevant source for `-e` semantics; `passwd`/`group`/`gshadow` primarily ensure account and membership context remains intact during failed mutations.

