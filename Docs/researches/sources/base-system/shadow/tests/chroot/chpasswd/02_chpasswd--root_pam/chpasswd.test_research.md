# Research: sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/chpasswd.test

Source group: `group-004672-22ea39e9e21d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/chpasswd.test`

### Purpose
Shell test validating `chpasswd --root <chroot>` behavior in PAM-enabled path: password updates should apply inside chrooted `/etc/shadow` while host account DB files remain unchanged.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- Shared helpers:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; clean_chroot; restore_config' 0`
- Core action:
  - `echo 'nobody:test\nlp:test2' | chpasswd --root $PWD/tmp/root`
- Verification:
  - `compare_file.pl` compares host and chroot copies of `passwd`, `group`, `shadow`, `gshadow` against fixtures.
- Cleanup of lock/backup artifacts:
  - `tmp/root/etc/.pwd.lock`, `tmp/root/etc/shadow-`

### Dependencies
- Runtime tools: `sh`, `chpasswd`, `rm`.
- Test harness scripts: `common/config.sh`, `common/log.sh`.
- Comparator utility: `../../../common/compare_file.pl`.
- Fixture trees: `config/`, `config_chroot/`, `data/`, and prepared `tmp/root`.

### Integration role
Part of shadow test suite’s chroot coverage; ensures `--root` writes account password changes in target rootfs and does not mutate host `/etc/*` unexpectedly.

### Risks / observations
- `log_start` text says “change a group” though test changes passwords (message mismatch only).
- Assumes `prepare_chroot` and fixture states are deterministic; external host drift could break host-file comparisons.
- Relies on explicit cleanup of lock/backup files; leftover artifacts would cause flaky reruns.

### Study notes
- Good example of harness pattern: save/modify config, trap-driven rollback, fixture comparison.
- Demonstrates separation of host vs chroot expectations (`config/*` vs `config_chroot/*`).
- Useful when tracing `chpasswd` file-touch behavior (`shadow`, lock files, backup files).

---

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config.txt`

### Purpose
Human-readable scenario notes for account/group topology used by this test case family.

### Important symbols / configuration
- Comments indicate known plaintext-to-hash context:
  - “no testsuite password”
  - root/myuser password labels.
- Describes `foo` group/admin memberships and intentional inconsistencies across DBs:
  - present only in `/etc/group` for one group
  - only in `/etc/gshadow` for another
  - mixed member/admin combinations.

### Dependencies
- Not executable itself; likely consumed indirectly as documentation for generated fixture files under `config*`/`data`.

### Integration role
Defines edge-condition intent for fixture design, especially mismatches between `group` and `gshadow` to test robustness of account tooling against imperfect real-world group metadata.

### Risks / observations
- Free-form prose, no schema enforcement; may drift from actual fixture contents.
- If fixture updates are made without updating this note, debugging assumptions can become wrong.

### Study notes
- Treat as intent metadata, not source of truth.
- Cross-check with concrete fixture files when diagnosing test failures or changing expected outputs.

