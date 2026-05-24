# Research: sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/login.defs

Source group: `group-004621-024b23e5b250`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/group`
- **Purpose**: Fixture group database for the `chage` interactive test environment.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `tty`, etc.) plus test-relevant custom entries (`foo:x:1000:`).
  - Group format is `name:password-placeholder:GID:members`; members are mostly empty.
- **Dependencies**:
  - Must align with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/passwd ) GID references.
  - Paired with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/gshadow ) for secure group metadata consistency.
- **Integration role**:
  - Provides deterministic GID/name resolution when `chage` and related account tools inspect user/group context.
- **Risks**:
  - Some `passwd` GIDs (notably `424242`) are not defined here, which may be intentional but can affect strict validation behavior in some tools.
- **Study notes**:
  - Presence of Debian-like defaults suggests this fixture emulates a realistic distro baseline rather than minimal synthetic data.

### `sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/gshadow`
- **Purpose**: Secure group shadow counterpart to `group` for test isolation.
- **Important symbols/config**:
  - Most groups use `*` (no valid group password).
  - `crontab` and `Debian-exim` use `x`, matching the split-file style where `group` holds placeholder and `gshadow` is authoritative.
- **Dependencies**:
  - Must stay name-synchronized with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/group ).
- **Integration role**:
  - Ensures shadow suite utilities behave as if secure group password storage is enabled.
- **Risks**:
  - Name drift between `group` and `gshadow` can create parser/lookup failures or misleading test outcomes.
- **Study notes**:
  - No admins/members populated; this keeps tests focused on account aging, not group membership semantics.

### `sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/login.defs`
- **Purpose**: Global policy fixture for shadow/login tools, including defaults that `chage` may read or interact with indirectly.
- **Important symbols/config**:
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID allocation bounds: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`.
  - Login behavior controls (`LOGIN_RETRIES`, `LOGIN_TIMEOUT`, `DEFAULT_HOME`, logging toggles).
- **Dependencies**:
  - Consumed by shadow utilities; behavior may still be PAM-overridden per comments.
  - Interacts conceptually with aging fields in [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/shadow ).
- **Integration role**:
  - Establishes baseline defaults so test behavior is reproducible when values are omitted in per-user records.
- **Risks**:
  - Some options are marked obsolete/PAM-handled; tests relying on them can become brittle across environments/tool versions.
- **Study notes**:
  - File is heavily commented Debian-style; useful for understanding intended precedence and historical compatibility assumptions.

### `sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/passwd`
- **Purpose**: User account identity fixture (non-secret fields) for `chage` interactive tests.
- **Important symbols/config**:
  - Standard system users plus test users `myuser1`..`myuser7`.
  - Test users share primary GID `424242` and have sequential UIDs `424242`..`424248`.
  - Shell/home mostly `/bin/bash` and `/home` for test users.
- **Dependencies**:
  - Password/aging details are in matching entries in [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/shadow ).
  - GID linkage expected via [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/group ).
- **Integration role**:
  - Supplies the account namespace that interactive `chage` operations target.
- **Risks**:
  - Undeclared group `424242` in `group` may produce environment-specific warnings or lookup behavior.
- **Study notes**:
  - The multiple similar test users imply scenario-based coverage across varied aging states defined in `shadow`.

### `sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/shadow`
- **Purpose**: Core password-aging fixture driving `chage` interactive behavior checks.
- **Important symbols/config**:
  - Format: `login:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `myuser1` baseline default-like values.
  - `myuser2` altered aging (`min=1`, `max=99996`, `warn=5`) to test non-default update/display paths.
  - `myuser3`/`myuser4` use `expire` (`0` and `1`) variants.
  - `myuser5`/`myuser6`/`myuser7` vary `inactive` (`0`/`1`) and expiration combinations.
  - Locked/system entries use `*` or `!` (`Debian-exim`).
- **Dependencies**:
  - Must align one-to-one by username with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/passwd ).
  - Defaults in [`login.defs`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chage/25_chage_interactive/config/etc/login.defs ) provide policy context.
- **Integration role**:
  - Primary data source `chage` reads/writes in this test; crafted rows represent edge/boundary states for interactive prompts and validations.
- **Risks**:
  - Uses `$1$` (MD5 crypt), obsolete for real systems; fine for fixtures but can be misleading if reused outside tests.
  - Date fields are day-count integers (epoch-day style); misunderstanding units can cause off-by-days interpretation in analysis.
- **Study notes**:
  - This is the most semantically dense fixture in the group; mapping each `myuserN` to a specific aging edge case is key for understanding expected test assertions.

