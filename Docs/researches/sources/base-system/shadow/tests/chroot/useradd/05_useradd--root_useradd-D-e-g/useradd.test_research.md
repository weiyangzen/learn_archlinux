# Research: sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/useradd.test

Source group: `group-004766-52c7de8140d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/config.txt`

### Purpose
Defines the synthetic account/group state expected by this chroot-based `useradd` test scenario, especially mixed membership/admin cases across `/etc/group` and `/etc/gshadow`.

### Important symbols / configuration
- Password comments:
  - root password marker: `rootF00barbaz`
  - `myuser` password marker: `myuserF00barbaz`
- User/group fixtures for `foo`:
  - member of `users` only in `/etc/group`
  - member of `tty` only in `/etc/gshadow`
  - member of `floppy`
  - admin of `disk`
  - admin+member of `fax`
  - admin+member of `cdrom` (only in `/etc/gshadow`)

### Dependencies
- Consumed indirectly by test setup tooling (likely `change_config`/fixture generation in common test utilities).
- Assumes shadow suite supports separate semantics for `/etc/group` vs `/etc/gshadow`.

### Integration role
Acts as declarative fixture input for validating that `useradd` default updates in chroot do not corrupt existing passwd/group/shadow/gshadow relationships.

### Risks
- Divergence between `/etc/group` and `/etc/gshadow` entries is intentional here; maintainers may “normalize” it accidentally and weaken coverage.
- Commented password markers are non-executable metadata; if setup scripts change parsing behavior, fixture intent may be lost.

### Study notes
- This file is scenario documentation plus fixture hints, not executable test logic.
- Useful for understanding edge cases around group admin/member storage split.

---

## FILE: `sources/base-system/shadow/tests/chroot/useradd/05_useradd--root_useradd-D-e-g/useradd.test`

### Purpose
Executable regression test verifying `useradd -D --root ... -e ... -g ...` lists/sets defaults in a chroot without unintended host-file mutation, and with correct chroot `/etc/default/useradd` output.

### Important symbols / configuration
- Safety/flow controls:
  - `set -e`
  - failure trap: `trap '... clean_chroot; restore_config' 0`
- Harness functions (from common scripts):
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
  - `prepare_chroot`, `clean_chroot`
- Core command under test:
  - `useradd -D --root $PWD/tmp/root -e 2012-12-12 -g 424242`
- Assertions:
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` both host and chroot expectations
  - `diff -au data/useradd.default tmp/root/etc/default/useradd`
- Cleanup of lock/backup artifacts (`.pwd.lock`, `passwd-`, `group-`, `shadow-`, `gshadow-`, `useradd-`).

### Dependencies
- Shell + `useradd` binary (shadow tools).
- Relative harness scripts: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
- Fixture directories/files: `config/`, `config_chroot/`, `data/useradd.default`, `tmp/root`.

### Integration role
Part of shadow’s chroot test matrix for `useradd` defaults mode (`-D`) combined with expiration (`-e`) and base group (`-g`) under `--root`; validates isolation and deterministic file outcomes.

### Risks
- Path typo risk: `config_chroot/etc//group` has double slash; usually harmless on Unix but indicates brittle path handling.
- Test relies on strict fixture state and relative paths; running from wrong directory or altered harness can cause false failures.
- Hard-coded date/group id may become semantically stale if upstream behavior changes.

### Study notes
- This test is less about creating users and more about default configuration side effects.
- Host file checks ensure `--root` isolation contract is preserved.

