# Research: sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/grpunconv.test

Source group: `group-004714-f653688015c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/config.txt`

### Purpose
Defines the fixture scenario for a `grpunconv --root` test: a user/group state intentionally split across `/etc/group` and `/etc/gshadow` to validate merge/unshadow behavior.

### Important symbols / configuration
- Password hints (commented):  
  - `root`: `rootF00barbaz`  
  - `myuser`: `myuserF00barbaz`
- Group membership/admin cases for `foo`:
  - Present only in `/etc/group`: `users`
  - Present only in `/etc/gshadow`: `tty`
  - Normal member case: `floppy`
  - Admin-only case: `disk`
  - Admin+member cases: `fax`
  - Admin+member only in `/etc/gshadow`: `cdrom`

### Dependencies
- Consumed indirectly by test setup helpers (`change_config`, `prepare_chroot`) and expected-output files under this test tree.
- Relies on shadow test harness conventions for generating `/etc/group` and `/etc/gshadow` states.

### Integration role
Acts as the human-readable scenario contract: it documents exactly which split states must be reconciled by `grpunconv` inside the chroot.

### Risks
- Drift risk: comments may diverge from actual fixture files in `config/`, `config_chroot/`, or `data/`.
- Coverage gap: focuses on membership/admin reconciliation, not malformed entries or permission failures.

### Study notes
- This fixture is designed to prove that `grpunconv` preserves semantic membership/admin data while eliminating the shadow group database in target root.

---

## FILE: `sources/base-system/shadow/tests/chroot/grpunconv/01_grpunconv--root/grpunconv.test`

### Purpose
End-to-end shell test verifying `grpunconv --root <chroot>` modifies only the chroot target and produces expected account database files.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging lifecycle:
  - `log_start`, `log_status`
- Safety/cleanup flow:
  - `save_config`
  - `trap ... clean_chroot; restore_config` on exit/failure
  - final `restore_config` and trap reset
- Core operation:
  - `grpunconv --root $PWD/tmp/root`
- Verification checks:
  - Host files unchanged (`config/etc/*` vs `/etc/*`)
  - Chroot files transformed as expected:
    - `tmp/root/etc/group` equals `data/group`
    - `tmp/root/etc/gshadow` must not exist
- Post-run lock/backup cleanup:
  - remove `.pwd.lock` and `*-` backup files inside chroot

### Dependencies
- External binary under test: `grpunconv`.
- Test harness helpers/functions from shared `common/`.
- `compare_file.pl` for deterministic file comparisons.
- Fixture trees: `config`, `config_chroot`, `data`, and runtime `tmp/root`.

### Integration role
Validates a key operational mode (`--root`) used for offline/chroot system administration. Also guards against regression where host `/etc/*` could be modified accidentally.

### Risks
- Requires privileges/environment where touching real `/etc/*` fixtures is controlled; fragile outside test harness isolation.
- Absolute reliance on exact file formatting/content; benign formatting differences could fail test.
- No explicit assertion on stderr/stdout diagnostics from `grpunconv`.

### Study notes
- Strong regression signal for target-root isolation:
  - host shadow/group/passwd state must remain baseline
  - chroot state must reflect unshadowed group data plus gshadow removal
- The explicit deletion of lock/backup artifacts indicates expected side effects from `grpunconv` execution that are normalized before teardown.

