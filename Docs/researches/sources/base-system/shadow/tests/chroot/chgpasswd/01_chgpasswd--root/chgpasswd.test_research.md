# Research: sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/chgpasswd.test

Source group: `group-004662-aa3bb5585ae8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/chgpasswd.test`

**Purpose**
- End-to-end test that verifies `chgpasswd --root <chroot>` updates group passwords inside a prepared chroot, without mutating host account databases.

**Important symbols/configuration**
- `set -e`: fail fast on any command error.
- `log_start`, `log_status`: lifecycle logging hooks from shared test helpers.
- `save_config` / `restore_config`: snapshot and restore host test config.
- `trap ... 0`: default failure cleanup path; cleared at end on success.
- `change_config`, `prepare_chroot`, `clean_chroot`: shared setup/teardown for chroot fixture.
- Core command under test:
  - `echo 'nogroup:test\nlp:test2' | chgpasswd --root $PWD/tmp/root -c SHA256`
  - Validates batch group password changes with SHA256 hashing in chroot context.
- Verification via `../../../common/compare_file.pl` against expected fixtures:
  - Host `/etc/passwd`, `/etc/group`, `/etc/shadow` must match baseline (`config/etc/*`).
  - Chroot files must match chroot expectations (`config_chroot/etc/*`, plus `data/gshadow`).

**Dependencies**
- External tool: `chgpasswd` (shadow suite binary under test).
- Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
- Fixture files/directories: `config`, `config_chroot`, `data`, `tmp/root`.

**Integration role**
- Part of shadow’s chroot test matrix for `chgpasswd`, specifically `--root` behavior.
- Confirms both correctness (expected gshadow/shadow/group state) and isolation (host files unchanged).

**Risks / edge concerns**
- Assumes deterministic hash output/format for `SHA256`; environment or implementation differences could make fixtures brittle.
- Manual cleanup of `tmp/root/etc/.pwd.lock` and `gshadow-` implies lock/backup artifacts may otherwise cause false diffs.
- Uses relative paths heavily; execution context must be the test file directory (handled by `cd $(dirname $0)`).

**Study notes**
- Good reference for expected side effects of `chgpasswd --root`: only chroot account DB files should change.
- Fixture split (`config` vs `config_chroot` vs `data/gshadow`) indicates host-vs-target invariants are explicitly tested.

---

## `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config.txt`

**Purpose**
- Human-readable scenario description for the test fixture account/group topology.

**Important symbols/configuration**
- Documents password assumptions:
  - “no testsuite password”
  - known root/myuser passwords in comments.
- Enumerates intentionally inconsistent membership/admin placement across `/etc/group` and `/etc/gshadow` for user `foo`:
  - membership only in one file for some groups (`users`, `tty`)
  - mixed member/admin combinations (`disk`, `fax`, `cdrom`, `floppy`).

**Dependencies**
- Conceptually tied to fixture files consumed by the test (`config*`, `data/gshadow`), though this file itself is descriptive text.

**Integration role**
- Serves as fixture intent documentation, helping interpret why expected outputs include nuanced `/etc/group` vs `/etc/gshadow` states.

**Risks / edge concerns**
- If fixture files drift from this text, maintainers may trust stale documentation and misread failures.
- Non-machine-validated comments can become outdated silently.

**Study notes**
- Useful for understanding shadow-group semantics and how tests exercise divergent group/gshadow representations.

