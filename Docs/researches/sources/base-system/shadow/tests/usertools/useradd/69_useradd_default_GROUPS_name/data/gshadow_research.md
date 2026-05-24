# Research: sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/data/gshadow

Source group: `group-007972-58fb48a524c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/data/group`
- **Purpose**: Baseline `/etc/group` fixture for a `useradd` test focused on default supplementary groups by **group name**.
- **Important symbols/config**:
  - `foo:x:1000:` defines a pre-existing group named `foo` (GID 1000).
  - `foo` is already listed as a member of `bin`, `adm`, `man`, `cdrom` (`...:foo` member lists), creating meaningful pre-state for membership logic.
  - Standard system groups (`root`, `users`, `nogroup`, etc.) provide realistic namespace.
- **Dependencies**:
  - Must align with `gshadow` group names and membership lists.
  - `foo` group/GID should align with `passwd`/`shadow` account records for `foo`.
- **Integration role**: Consumed by test harness as local account DB input when invoking `useradd` behavior under controlled conditions.
- **Risks**:
  - Name-vs-ID handling bugs if code incorrectly parses default GROUPS tokens.
  - Silent drift if group memberships differ from `gshadow`.
- **Study notes**: Track whether post-test assertions check group names directly, and whether duplicate or pre-existing memberships are deduplicated.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/data/gshadow`
- **Purpose**: Secure-group companion fixture (`/etc/gshadow`) matching `group` for the same scenario.
- **Important symbols/config**:
  - Entries mirror `group`; `bin/adm/man/cdrom:*::foo` repeats `foo` membership.
  - `foo:!::` indicates locked group password.
  - Mixed password markers (`*`, `x`, `!`) emulate realistic states.
- **Dependencies**:
  - One-to-one name consistency with `group`.
  - Membership fields should stay semantically aligned with `group` member lists.
- **Integration role**: Ensures tools that update both group databases are tested against coherent dual-file state.
- **Risks**:
  - Inconsistency between `group` and `gshadow` can cause false negatives/positives in user/group update tests.
- **Study notes**: Verify whether this test path actually mutates gshadow and whether lock marker handling matters for expected outcomes.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/data/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture with system accounts plus a non-system `foo` user.
- **Important symbols/config**:
  - `foo:x:1000:1000::/tmp/foo:/bin/foobar` sets user `foo` with UID/GID 1000 and unusual shell path.
  - `Debian-exim` and other service accounts create realistic heterogeneity.
- **Dependencies**:
  - `foo` primary GID 1000 should map to `group` entry `foo:x:1000:`.
  - Usernames must have corresponding `shadow` entries.
- **Integration role**: Defines existing-account namespace so `useradd` behavior can be validated against collisions and default-group assignment rules.
- **Risks**:
  - Existing `foo` account may trigger edge paths (name collision) depending on test operation.
  - Nonstandard shell (`/bin/foobar`) could reveal accidental validation coupling if parser is too strict.
- **Study notes**: Check the test driver for whether it creates another user or modifies defaults; this fixture suggests pre-existing identity state is intentional.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/data/shadow`
- **Purpose**: `/etc/shadow` fixture paired with `passwd`, including aging fields and lock states.
- **Important symbols/config**:
  - Most system accounts use locked `*`; `Debian-exim:!`.
  - `foo:!:@TODAY@:0:99999:7:12:13849:` includes `@TODAY@` placeholder in last-change field.
- **Dependencies**:
  - Username alignment with `passwd` is required.
  - `@TODAY@` depends on harness-time token substitution before execution/comparison.
- **Integration role**: Supplies authentication/aging metadata so account-management operations run with realistic shadow semantics.
- **Risks**:
  - If `@TODAY@` substitution fails, tests become date-sensitive or parse-invalid.
  - Aging-field mismatches can obscure group-related failures with unrelated account-policy errors.
- **Study notes**: Confirm where `@TODAY@` is expanded and whether expected outputs normalize dynamic dates.

