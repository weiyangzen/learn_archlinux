# Research: sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/gpasswd.test

Source group: `group-005906-14dd26836761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/config.txt`

**Purpose**
- Defines test account/group state used by this case, focused on mixed `/etc/group` vs `/etc/gshadow` membership/admin layouts before running `gpasswd -r`.

**Important symbols / configuration**
- Credentials documented in comments: `root` and `myuser` passwords (likely for harness/login helpers).
- Core fixture subject: user `foo` with intentionally varied group/admin placement:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` member
  - `disk` admin
  - `fax` admin+member
  - `cdrom` admin+member only in `/etc/gshadow`

**Dependencies**
- Consumed by surrounding shadow test harness (`change_config`, `save_config`, config staging under `config/etc/*`).

**Integration role**
- Provides baseline filesystem/account database state so the lock-file error path (`/etc/group.lock`) can be tested without ambiguity about unrelated account data.

**Risks**
- Split definitions across `/etc/group` and `/etc/gshadow` are fragile; if parser/fixture loading changes, expected “no mutation” checks may fail for reasons unrelated to lock handling.

**Study notes**
- This fixture is more complex than needed for only `users`; likely reused test style to ensure full DB consistency checks after failure.

---

## `sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/gpasswd.test`

**Purpose**
- Verifies `gpasswd -r users` fails cleanly when `/etc/group` is locked (`/etc/group.lock` exists), with correct exit status and no account DB modifications.

**Important symbols / flow**
- Harness setup:
  - `set -e`
  - sources `../../../common/config.sh` and `../../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`, logging via `log_start` / `log_status`
- Failure trap:
  - `trap '... restore_config; rm -f /etc/group.lock' 0` ensures cleanup on any exit path.
- Test action:
  - `touch /etc/group.lock`
  - run `gpasswd -r users 2>tmp/gpasswd.err`
  - expects command failure; captures `status`, then asserts `status == 1`
- Assertions:
  - stderr matches golden file: `diff -au data/gpasswd.err tmp/gpasswd.err`
  - no file mutations: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
- Success path clears trap and restores config.

**Dependencies**
- External binaries/scripts: `gpasswd`, `diff`, `compare_file.pl`, shell utilities.
- Test data/golden artifacts: `data/gpasswd.err`, `config/etc/*`, temp path `tmp/`.

**Integration role**
- Negative-path regression test for lock handling in group database operations; confirms both UX (error message/status) and transactional safety (no partial writes).

**Risks**
- Hard-coded expected status `1` may break if upstream error-code conventions change.
- Requires permission to create `/etc/group.lock`; environment/container policies can cause false failures.
- `set -e` + compound failure-capture idiom is brittle if command structure is modified.

**Study notes**
- Good pattern for destructive-tool testing: induce lock, validate failure signal, then assert global file immutability.

