# Research: sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config.txt

Source group: `group-004704-b899b4e81064`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config.txt`

### Purpose
Defines the test scenario’s account/group relationships for a `grpck --sort --root` chroot test. It documents intentional inconsistencies and role mappings that the prepared fixture data should embody.

### Important symbols/configuration
- Credential comments:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Relationship directives (human-readable fixture intent):
  - `foo` in `users` only in `/etc/group`
  - `foo` in `tty` only in `/etc/gshadow`
  - `foo` member of `floppy`
  - `foo` admin of `disk`
  - `foo` admin+member of `fax`
  - `foo` admin+member of `cdrom` only in `/etc/gshadow`

### Dependencies
- Consumed indirectly by test setup helpers (`change_config`, chroot preparation) from shared test framework scripts.
- Requires matching generated fixture files under `config/`, `config_chroot/`, and `data/`.

### Integration role
Acts as declarative source-of-truth for expected group/gshadow edge cases used to verify sorting and consistency handling in chrooted `grpck` execution.

### Risks
- Drift risk: comments/intended relationships may diverge from actual fixture files if generators/manual edits are inconsistent.
- Security hygiene: plaintext password hints are test-only but could be misread outside test context.

### Study notes
- This file is descriptive, not executable.
- Key learning target: split membership/admin semantics across `/etc/group` and `/etc/gshadow` and how `grpck --sort` preserves/normalizes them.

---

## FILE: `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/grpck.test`

### Purpose
End-to-end shell test ensuring `grpck --sort --root <chroot>` sorts group databases inside chroot without mutating host account files.

### Important symbols/configuration
- Safety/flow controls:
  - `set -e` for fail-fast behavior.
  - `trap ... 0` to restore config and clean chroot on exit/failure.
- Shared framework imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Core action:
  - `grpck --sort --root $PWD/tmp/root`
- Assertions via fixture comparison:
  - Host files (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`) compared against `config/etc/*`
  - Chroot files compared against `config_chroot/*` or sorted expectations in `data/group` and `data/gshadow`
- Cleanup of lock/backup artifacts:
  - `.pwd.lock`, `group-`, `gshadow-`

### Dependencies
- External binary: `grpck` from shadow tools.
- Perl comparator: `../../../common/compare_file.pl`.
- Helper functions from common scripts:
  - `save_config`, `restore_config`, `change_config`, `prepare_chroot`, `clean_chroot`, `log_start`, `log_status`.
- Prebuilt fixtures in local `config*` and `data/` trees.

### Integration role
Part of shadow test matrix for chroot behavior; validates that `--root` scopes modifications correctly and that sorting affects chroot group/gshadow ordering while host state remains intact.

### Risks
- Environment coupling: assumes permission and ability to prepare chroot + manipulate `/etc` through framework.
- Fragility to tool output/order changes: strict file comparison can fail on benign formatting/order shifts.
- Trap semantics: using `trap ... 0` (EXIT) means restoration runs on all exits; script must clear trap at end (it does) to avoid duplicate side effects.

### Study notes
- Valuable pattern: dual verification (host unchanged + chroot changed as expected).
- `data/group` and `data/gshadow` appear to represent canonical sorted outcomes after `grpck --sort`.

