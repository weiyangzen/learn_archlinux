# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/21_chgpasswd_password_SHA256_rounds_9000/config/etc/gshadow

Source group: `group-005714-9e7398727978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Static group database fixture for test `21_chgpasswd_password_SHA256_rounds_9000`; provides baseline `/etc/group` state before `chgpasswd` runs.
- **Important symbols/config**:
  - Standard `name:x:GID:members` format.
  - Broad Debian-like system group set (`root`, `daemon`, `sudo`, `users`, `nogroup`, `Debian-exim`, etc.).
  - Mostly empty member lists, so test focus is likely password metadata rather than membership mutation.
- **Dependencies**:
  - Must stay aligned with `gshadow` group names/GIDs.
  - Indirectly related to `passwd` via primary GIDs used by users.
- **Integration role**:
  - Acts as canonical non-secret group map while `gshadow` carries secure group password data.
  - Gives deterministic IDs for reproducible test behavior.
- **Risks**:
  - Name/GID drift vs `gshadow` or `passwd` can cause tool failures or ambiguous test results.
  - Extra/missing groups can change expected output ordering or diff behavior.
- **Study notes**:
  - `x` placeholder indicates real secret material expected in `gshadow`, not here.

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture for the same test; primary target file for group-password hashing behavior.
- **Important symbols/config**:
  - `name:password:admins:members` format.
  - Most groups use `*` (no valid group password).
  - `crontab` and `Debian-exim` use `x`, which is notable and may be intentional test input for password-field transition behavior.
- **Dependencies**:
  - Must mirror group names from `/etc/group`.
  - Behavior depends on `chgpasswd` hashing policy (SHA256 + rounds 9000 likely configured elsewhere).
- **Integration role**:
  - Expected file where `chgpasswd` writes updated hashed group passwords.
- **Risks**:
  - Misinterpreting `*`, `!`, `x` semantics can produce false positives in assertions.
  - Missing corresponding `/etc/group` entries may make updates invalid.
- **Study notes**:
  - No SHA256 hash appears yet; this looks like pre-change fixture state.

### `config/etc/passwd`
- **Purpose**: User account fixture to complete NSS/account context during test execution.
- **Important symbols/config**:
  - `name:x:UID:GID:GECOS:home:shell` format.
  - Debian-like system users plus `Debian-exim`; mostly non-login shells.
  - Primary GIDs match group IDs expected in `/etc/group`.
- **Dependencies**:
  - GID consistency with `/etc/group`.
  - Username alignment with `/etc/shadow`.
- **Integration role**:
  - Probably ancillary for environment completeness; `chgpasswd` (group tool) may not directly mutate this file in this case.
- **Risks**:
  - UID/GID mismatch vs other fixtures can break account resolution and mask real `chgpasswd` behavior.
- **Study notes**:
  - No plaintext passwords here (`x` placeholders), as expected with separate shadow file.

### `config/etc/shadow`
- **Purpose**: Secure user password fixture accompanying `passwd`; likely not the direct mutation target for this grouptools test.
- **Important symbols/config**:
  - `name:hash:lastchg:min:max:warn:inactive:expire:reserved` format.
  - `root` has `$1$...` hash (MD5-crypt), others mostly `*` (locked/unusable), `Debian-exim` uses `!`.
  - Aging fields are populated (`12977/12991`, `0:99999:7`).
- **Dependencies**:
  - Must match usernames in `/etc/passwd`.
  - Test harness likely requires coherent shadow/passwd pair even if only group passwords are under test.
- **Integration role**:
  - Provides realistic baseline auth state; helps ensure account tools run without unrelated file-format errors.
- **Risks**:
  - Presence of MD5 hash for `root` can confuse analysis if one assumes this test targets user-password SHA256 (it appears to target **group** password hashing).
- **Study notes**:
  - Absence of SHA256 hashes here supports that SHA256-rounds check is likely in `gshadow` output, not `shadow`.

