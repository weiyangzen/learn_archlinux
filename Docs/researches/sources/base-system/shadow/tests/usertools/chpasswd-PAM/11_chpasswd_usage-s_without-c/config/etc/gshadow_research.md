# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/config/etc/gshadow

Source group: `group-007591-a9a381cda053`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group` (sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/config/etc/group)

- **Purpose**: Static `/etc/group` fixture for a `chpasswd` PAM test case (`-s` without `-c`), providing baseline group database contents.
- **Important symbols/config**:
  - Standard group entry format: `name:passwd:GID:members`.
  - Mostly system groups with fixed low GIDs (`root:0`, `daemon:1`, etc.).
  - Includes regular/admin-relevant groups like `sudo`, `users`, `nogroup`, plus service groups (`www-data`, `Debian-exim`).
- **Dependencies**:
  - Parsed jointly with [`gshadow`] for secure group metadata.
  - Consumed by NSS/shadow tooling in test environment.
- **Integration role**:
  - Supplies deterministic GID and group-name universe so account/password operations run against known identity data.
- **Risks / quirks**:
  - Membership lists are empty across entries; tests involving supplementary-group membership changes are not covered by this fixture.
  - Any mismatch with `passwd` primary GIDs would break account resolution; current values appear consistent for listed service users.
- **Study notes**:
  - Presence of Debian-like defaults indicates fixture mirrors a Debian baseline user/group layout.

---

### `config/etc/gshadow` (sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/config/etc/gshadow)

- **Purpose**: Secure group shadow companion to `/etc/group` for the same PAM test fixture.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most groups use `*` in password field (group password disabled/locked semantics).
  - `crontab` and `Debian-exim` use `x`, signaling linkage/placeholder style used by fixture.
- **Dependencies**:
  - Must stay name-aligned with `/etc/group`; shadow tools expect coherent pair.
- **Integration role**:
  - Enables test harness to run utilities in an environment with both public and shadow group databases present, avoiding partial-db behavior.
- **Risks / quirks**:
  - Empty admin/member fields across file mean no test coverage for gshadow-managed group administrators or explicit membership lists.
  - Inconsistent lock markers (`*` vs `x`) may be intentional fixture variety; worth validating against expected parser behavior.
- **Study notes**:
  - File is minimalistic but structurally complete, good for isolating password-update behavior away from group-management complexity.

---

### `config/etc/passwd` (sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/config/etc/passwd)

- **Purpose**: Baseline account database for the test case, including one non-system test user (`foo`).
- **Important symbols/config**:
  - Format: `user:passwd:UID:GID:gecos:home:shell`.
  - `foo:x:1000:1000::/nonexistent:/bin/sh` appears to be the likely target test user.
  - `Debian-exim` uses `/bin/false`, typical non-login service account behavior.
  - `nobody` and many classic system accounts included for realistic environment shape.
- **Dependencies**:
  - Must map to `/etc/group` GIDs and `/etc/shadow` password records for full account validity.
  - `x` in passwd field indicates shadow-backed password storage.
- **Integration role**:
  - Provides user identities against which `chpasswd` input is validated and updated under PAM.
- **Risks / quirks**:
  - `foo` has home `/nonexistent`; login/session tests are out-of-scope by design.
  - `foo` is present here but not present in provided `shadow` fixture, which can intentionally trigger create/update edge paths or failures depending on test setup.
- **Study notes**:
  - This file is the clearest indicator that the case is about controlled password update behavior for at least one non-system account.

---

### `config/etc/shadow` (sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/config/etc/shadow)

- **Purpose**: Shadow password database fixture used by `chpasswd` PAM test logic.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt style hash (`$1$...`), establishing preexisting hashed-password state.
  - Most system users are locked with `*`; `Debian-exim` uses `!` (also locked semantics).
  - Aging fields mostly `0:99999:7` style defaults.
- **Dependencies**:
  - Must correspond to `/etc/passwd` account names for normal shadow operations.
  - Parsed/updated by `chpasswd` via shadow/PAM stack under test.
- **Integration role**:
  - Core state mutated or checked by the `chpasswd` scenario; hash and lock markers are critical expected-value anchors.
- **Risks / quirks**:
  - Missing `foo` entry despite `foo` existing in `passwd` is a key edge condition; behavior depends on whether tool/test expects create-on-update, rejection, or prior provisioning.
  - Mixed lock markers (`*`, `!`) may expose parser/behavior differences across utilities or PAM modules.
- **Study notes**:
  - If this case fails unexpectedly, first inspect how the harness initializes shadow entries for new/non-shadow users and how `-s` path interacts with PAM vs direct crypt options.

