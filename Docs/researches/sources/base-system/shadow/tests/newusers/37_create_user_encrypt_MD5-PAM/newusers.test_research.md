# Research: sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/newusers.test

Source group: `group-006733-50e081a80daa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/config.txt`

- **Purpose**: Empty file; appears to be a placeholder metadata/config artifact for the test case directory.
- **Important symbols/configuration**: None in-file (0 bytes).
- **Dependencies**: None directly.
- **Integration role**: No executable/test logic comes from this file; effective test configuration is in sibling `config/` and `data/` directories.
- **Risks**: Can mislead readers into expecting inline config; real knobs are elsewhere.
- **Study notes**: For this case, inspect `config/etc/pam.d/*` and `data/*` to understand MD5 behavior.

### `sources/base-system/shadow/tests/newusers/37_create_user_encrypt_MD5-PAM/newusers.test`

- **Purpose**: End-to-end test that `newusers` creates a user and stores password hashes using MD5 via PAM.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `save_config` / `change_config` / `restore_config` from `../../common/config.sh`: snapshot and replace live `/etc/*` files from test fixtures.
  - `trap '... restore_config' 0`: ensures rollback on failure path.
  - `newusers data/newusers.list`: main action under test.
  - `../../common/compare_file.pl`: validates `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against templates (including dynamic tokens like `@TODAY@` and password-hash checks).
- **Dependencies**:
  - Shell + root-level write access to `/etc`.
  - `newusers` binary (shadow suite), Perl comparator script, and crypto tools used by comparator (`openssl`/`mkpasswd` paths).
  - Test fixture PAM files under `config/etc/pam.d/` (notably `common-password` with `pam_unix.so ... md5`, and `newusers` including `common-password`).
- **Integration role**: Regression coverage for the PAM-driven MD5 encryption path of `newusers`, plus file-format/entry integrity across passwd/group/shadow/gshadow.
- **Risks**:
  - MD5 may be disabled/deprecated (e.g., policy/FIPS), causing environment-dependent failures.
  - Test is tightly coupled to full fixture snapshots of system account files; distro/layout drift can break expectations.
  - Touches real `/etc` in test environment; relies on cleanup correctness.
- **Study notes**:
  - Input user is `foo` from `data/newusers.list`.
  - Expected shadow entry uses `@PASS_MD5 fooPass@` token, verified by the comparator against actual hash output.

