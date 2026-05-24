# Research: sources/base-system/shadow/tests/passwd/14_passwd_--inactive_root/config/etc/gshadow

Source group: `group-006875-e13d37006553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/14_passwd_--inactive_root/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `passwd --inactive root` test case, defining group namespace and GID mappings.
- **Important symbols/config**: Standard system groups (`root` GID 0, `shadow` GID 42, `nogroup` 65534), service groups (`www-data`, `Debian-exim`, `crontab`), and test user group `foo:x:1000:`.
- **Dependencies**: Must align with `/etc/passwd` primary GIDs (`root:0`, `foo:1000`, `Debian-exim:102`) and `/etc/gshadow` group names.
- **Integration role**: Provides NSS/group resolution context while `passwd` updates account aging data; helps ensure account operations run in a realistic distro-like identity database.
- **Risks**: Drift between group and passwd/gshadow fixtures can create false failures unrelated to `--inactive`; duplicate/missing GIDs or names would invalidate test assumptions.
- **Study notes**: Group passwords are placeholder `x` (actual secure metadata in `gshadow`), with mostly empty member lists to keep focus on account-aging behavior.

### `sources/base-system/shadow/tests/passwd/14_passwd_--inactive_root/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for `/etc/group`.
- **Important symbols/config**: Mostly locked group-password markers `*`; notable `x` entries for `crontab` and `Debian-exim`; empty admin/member fields throughout.
- **Dependencies**: 1:1 group-name correspondence expected with `/etc/group`; parsed by shadow utilities when group metadata is consulted.
- **Integration role**: Completes the auth/group fixture set so test execution occurs with both public and shadow group files present.
- **Risks**: Name mismatch with `/etc/group` can break group lookups; unusual password markers may alter behavior in tooling that validates group password state.
- **Study notes**: No explicit group admins/members are encoded here; this fixture is minimal and stability-oriented.

### `sources/base-system/shadow/tests/passwd/14_passwd_--inactive_root/config/etc/passwd`
- **Purpose**: Baseline account identity fixture defining users, UIDs/GIDs, homes, and shells.
- **Important symbols/config**:  
  - `root:x:0:0:...:/bin/bash` (interactive admin account under test).  
  - `foo:x:1000:1000:::/bin/false` (non-login test user).  
  - `Debian-exim:x:102:102::...:/bin/false` (service account).  
  - Multiple classic system accounts (`daemon`, `bin`, `www-data`, `nobody`, etc.).
- **Dependencies**: Uses `/etc/shadow` for password/aging details (`x` placeholders); primary GIDs must exist in `/etc/group`.
- **Integration role**: Supplies account records that `passwd` targets; root entry is the key subject for `--inactive` behavior.
- **Risks**: If root shell/home/UID semantics differ from test expectations, behavior may diverge; missing account parity with shadow causes parser/update failures.
- **Study notes**: Mix of login-capable (`root`) and locked/non-login accounts (`/bin/false`) helps isolate aging logic from interactive login behavior.

### `sources/base-system/shadow/tests/passwd/14_passwd_--inactive_root/config/etc/shadow`
- **Purpose**: Secure password and aging fixture; primary file affected by `passwd --inactive`.
- **Important symbols/config**:  
  - Root line: `root:$1$...:12991:0:99999:7:::` (MD5-crypt hash, aging set, inactive/expire empty initially).  
  - Most system users: `*` password marker, same aging template `12977:0:99999:7:::`.  
  - `Debian-exim:!` (explicitly locked).  
  - `foo:$1$...` hashed password.
- **Dependencies**: Username correspondence with `/etc/passwd` is required; `passwd` writes here when changing inactivity settings.
- **Integration role**: Core assertion surface for this test: `--inactive root` should mutate root’s inactivity-related field(s) in this file.
- **Risks**: Hardcoded day counts (`12977`, `12991`) are historical/static; tests relying on exact untouched values can be brittle if fixtures are regenerated. MD5 `$1$` hashes are legacy and intentionally insecure by modern standards, but acceptable in deterministic tests.
- **Study notes**: Shadow field order matters for analysis: `login:hash:lastchg:min:max:warn:inactive:expire:reserved`; root currently has blank `inactive` prior to command-driven update.

