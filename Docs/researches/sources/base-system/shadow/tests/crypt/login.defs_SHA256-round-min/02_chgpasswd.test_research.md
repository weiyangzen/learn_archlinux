# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/02_chgpasswd.test

Source group: `group-005150-4bbc74248bcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `01_chpasswd.test`
**Purpose**
- End-to-end test for `chpasswd` under `login.defs_SHA256-round-min`, validating that a user password hash is generated with SHA-256 and the expected minimum rounds (`2000`).

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports test harness helpers.
- `save_config` / `restore_config`: snapshot and restore system account files.
- `change_config`: applies test-specific login/crypt config (implied by directory name).
- `trap 'log_status ...; restore_config' 0`: guarantees cleanup and failure log on exit unless cleared.
- `echo nobody:test | chpasswd`: operation under test.
- `compare_file.pl` checks exact file state for:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `01_chpasswd/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`
- `grep -q '^nobody:\$5\$rounds=2000\$' /etc/shadow`: explicit assertion of SHA-256 (`$5$`) with rounds field.

**Dependencies**
- Runtime tools: `chpasswd`, `grep`, shell.
- Project test utilities: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture files under `config/etc/` and `01_chpasswd/`.

**Integration role**
- Verifies crypt policy propagation from login.defs-style config into `chpasswd` output, while ensuring no unintended changes to unrelated account databases.

**Risks / fragility**
- Mutates real `/etc/*` files; relies on strict cleanup.
- Assumes `nobody` account/group baseline and fixture alignment with host state.
- Grep anchors only prefix up to trailing `$`; format changes in hash encoding could break test.

**Study notes**
- Inspect `change_config` implementation to confirm exactly how `SHA_CRYPT_MIN_ROUNDS=2000` is injected.
- Compare `01_chpasswd/shadow` fixture to understand full expected hash structure beyond the rounds prefix.

---

### `02_chgpasswd.test`
**Purpose**
- End-to-end test for `chgpasswd` group password hashing under the same SHA-256 min-rounds policy, expecting `rounds=2000` in `/etc/gshadow`.

**Important symbols / configuration**
- Same harness/control flow as file 01: `set -e`, sourced common scripts, `save_config`, `change_config`, exit `trap`.
- `echo nogroup:test | chgpasswd`: operation under test.
- File integrity checks:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - `/etc/gshadow` vs `02_chgpasswd/gshadow`
- `grep -q '^nogroup:\$5\$rounds=2000\$' /etc/gshadow`: asserts SHA-256 with expected rounds in group shadow entry.

**Dependencies**
- Runtime tools: `chgpasswd`, `grep`, shell.
- Same shared test harness and Perl comparator.
- Fixtures under `config/etc/` and `02_chgpasswd/`.

**Integration role**
- Complements `01_chpasswd.test` by covering group-password path (`gshadow`) so crypt-round policy is validated for both user and group password management commands.

**Risks / fragility**
- Same system-file mutation risk and cleanup dependence.
- Assumes `nogroup` exists and is writable by test setup.
- Tight coupling to exact fixture snapshots can cause failures on distro/account-db differences.

**Study notes**
- Check whether `chgpasswd` and `chpasswd` share crypt backend/options in source; this pair suggests a common policy surface that should stay behaviorally consistent.
- Review `02_chgpasswd/gshadow` fixture for expected non-hash-field invariants (locking flags, separators).

