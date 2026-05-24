# Research: sources/base-system/shadow/tests/chage/18_chage-d_no_shadow_entry/data/shadow

Source group: `group-004601-972575bb3ebe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/18_chage-d_no_shadow_entry/data/passwd`

- **Purpose**
  - Test fixture for `/etc/passwd` in `shadow`’s `chage` test case `18_chage-d_no_shadow_entry`.
  - Defines the account set and baseline UID/GID/shell metadata used when `chage` resolves users.

- **Important symbols/configuration**
  - Standard passwd schema: `name:passwd:uid:gid:gecos:home:shell`.
  - Most system users use `*`/`x` in field 2 (non-login or shadow-backed).
  - `foo:abc:1000:1000::/nonexistent:/bin/sh` is notable:
    - Regular UID 1000 user.
    - Password-like value kept in passwd field (`abc`) instead of `x`, which can affect shadow behavior assumptions in tests.

- **Dependencies**
  - Parsed by account lookup code (`getpwnam`-style behavior) and the test harness invoking `chage`.
  - Semantically coupled to the sibling `data/shadow` file for password-aging state.

- **Integration role**
  - Provides the authoritative user list for the scenario; `chage` target user resolution starts here before shadow aging updates/checks.

- **Risks**
  - Divergence between passwd field-2 conventions (`x` vs literal) may cause behavior differences across platforms/config.
  - Fixture is Debian-like and static; portability assumptions can hide distro-specific edge cases.

- **Study notes**
  - Compare each passwd username with shadow entries to understand what “no_shadow_entry” is testing at runtime (likely via test actions, not obvious from fixture alone).
  - `foo` is the most likely edge-account in this dataset due to atypical passwd password field.


### `sources/base-system/shadow/tests/chage/18_chage-d_no_shadow_entry/data/shadow`

- **Purpose**
  - Companion `/etc/shadow` fixture for the same `chage` test.
  - Supplies password-aging fields that `chage -d` manipulates/reads.

- **Important symbols/configuration**
  - Shadow schema: `name:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - Most accounts use `*:12977:0:99999:7:::` (locked/no real hash with standard aging defaults).
  - `root` has a real hash and `lastchg=12991`.
  - `foo:!:12977:0:99999:7:::` is explicitly locked.
  - `bin:*:15228::::::` is structurally different (many empty aging fields), a likely edge-case line.

- **Dependencies**
  - Parsed by shadow library routines used by `chage`.
  - Must stay logically aligned with `data/passwd` usernames for expected lookup/update behavior.

- **Integration role**
  - Carries the mutable aging data for test assertions around `-d` (last password change date) behavior.

- **Risks**
  - Mixed record styles (`99999:7` defaults vs sparse `bin` entry) may trigger parser/version-specific behavior.
  - Day-count values are absolute epoch-day numbers; assertions can be brittle if test logic assumes specific baselines.

- **Study notes**
  - Despite test name containing `no_shadow_entry`, this fixture includes entries for all passwd users; missing-entry behavior may be induced during test execution or for a specific operation path.
  - `foo` and `bin` are key rows to inspect first when tracing edge-condition intent.

