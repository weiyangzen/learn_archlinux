# Research: sources/base-system/shadow/tests/usertools/usermod/21_usermod_rename_user_no_gshadow_file/usermod.test

Source group: `group-008094-cf2fbfc7d509`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` (21_usermod_rename_user_no_gshadow_file)

**Purpose**
- Defines the fixture state for user/group membership before the test runs, specifically crafted to include mixed `/etc/group` vs `/etc/gshadow` placements.

**Important symbols / configuration**
- User `foo` appears in multiple relationship types:
  - Member in `users` (only in `/etc/group`)
  - Member in `tty` (only in `/etc/gshadow`)
  - Member in `floppy`
  - Admin of `disk`
  - Admin + member of `fax`
  - Admin + member of `cdrom` (only in `/etc/gshadow`)
- “only in …” markers intentionally create split-brain metadata between group and gshadow sources.

**Dependencies**
- Consumed by shared test harness functions (`change_config` / setup logic from common scripts) to materialize account database files.

**Integration role**
- Acts as the declarative input for a regression scenario: rename user when `gshadow` is absent at execution time, while membership/admin data originally referenced both files.

**Risks**
- Ambiguity if fixture loader behavior changes (how “only in” is enforced).
- If group database semantics differ across environments, expected outputs may drift.

**Study notes**
- This fixture is designed to test robustness against missing `/etc/gshadow`, not merely normal rename flow.
- Coverage includes both member lists and administrator lists across multiple groups.

---

### `usermod.test` (21_usermod_rename_user_no_gshadow_file)

**Purpose**
- End-to-end shell test verifying `usermod -l foo2 foo` correctly updates account/group state when `/etc/gshadow` is removed before rename.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... restore_config' 0` for cleanup/failure logging.
- Core operation:
  - `rm -f /etc/gshadow`
  - `usermod -l foo2 foo`
- Assertions via `compare_file.pl` against golden files:
  - `data/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
- Final invariant:
  - `test ! -f /etc/gshadow` (tool must not recreate it in this scenario).

**Dependencies**
- Shadow test framework helpers (`config.sh`, `log.sh`, `compare_file.pl`).
- System tools: `rm`, `usermod`, POSIX shell.
- Expected output fixtures under `data/`.

**Integration role**
- Regression test in `usertools/usermod` suite, validating rename behavior in degraded auth-db conditions (missing gshadow) while preserving consistency in primary account/group files.

**Risks**
- Highly environment-sensitive: directly manipulates `/etc/*`; requires isolated test root/chroot.
- Could produce false negatives if NSS/PAM or distro patches alter `usermod` side effects.
- Cleanup robustness depends on trap path and common helper correctness.

**Study notes**
- The test focuses on correctness of resulting files, not intermediate warnings/messages.
- Key behavioral contract: rename updates relevant entries without requiring or regenerating `/etc/gshadow`.

