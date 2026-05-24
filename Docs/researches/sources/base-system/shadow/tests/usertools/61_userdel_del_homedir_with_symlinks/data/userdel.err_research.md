# Research: sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/data/userdel.err

Source group: `group-007553-b61d63734563`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/data/group`

- **Purpose**: Fixture for `/etc/group` in a `shadow` usertools test environment.
- **Important symbols/configuration**:
  - Standard system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`, etc.).
  - No `foo` group entry present.
  - Fourth field (member list) is empty for all groups.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names/GIDs.
  - Interacts indirectly with `passwd` primary group IDs.
- **Integration role**:
  - Provides baseline group database when running `userdel` behavior tests.
  - Absence of `foo` helps keep test focused on home/mail deletion paths, not group cleanup complexity.
- **Risks**:
  - If group names diverge from `gshadow`, parser or consistency checks may fail for reasons unrelated to symlink-home logic.
- **Study notes**:
  - This file is mostly “known-good distro-like defaults” to reduce noise in a targeted test.

### FILE: `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/data/gshadow`

- **Purpose**: Fixture for `/etc/gshadow` paired with `group`.
- **Important symbols/configuration**:
  - Matching group names; passwords mostly `*` (locked), with `x` for `crontab` and `Debian-exim`.
  - Admin/member lists are empty (`::`).
- **Dependencies**:
  - Must align 1:1 with `group` entries.
- **Integration role**:
  - Ensures user/group database stack is complete for tools that may read shadowed group metadata.
- **Risks**:
  - Any mismatch with `group` can create false negatives in user management tests.
- **Study notes**:
  - No test-specific principals are introduced here; this is stability scaffolding.

### FILE: `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/data/passwd`

- **Purpose**: Fixture for `/etc/passwd` used during `userdel` test execution.
- **Important symbols/configuration**:
  - Contains standard service/system accounts (`root`, `daemon`, `www-data`, `Debian-exim`, etc.).
  - Notably **does not include user `foo`**.
  - Shell/home patterns are distro-like (`/bin/sh`, service homes under `/var/...`).
- **Dependencies**:
  - Must be coherent with `shadow` user list and UID/GID mappings from `group`.
- **Integration role**:
  - Drives account existence checks for `userdel`; lack of `foo` account shapes expected behavior.
- **Risks**:
  - If test harness expects `foo` in passwd for this case, missing entry would alter control flow.
- **Study notes**:
  - Given companion `userdel.err`, the scenario likely validates non-fatal handling of missing mail spool while processing deletion context involving `foo`.

### FILE: `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/data/shadow`

- **Purpose**: Fixture for `/etc/shadow` credentials/aging data.
- **Important symbols/configuration**:
  - Locked/system passwords (`*`, `!`) except a hash for `root`.
  - Aging fields are populated uniformly (`12977/12991`, `0:99999:7` pattern).
  - No `foo` entry.
- **Dependencies**:
  - Must match usernames in `passwd`.
- **Integration role**:
  - Completes account metadata required by `userdel`/libshadow codepaths.
- **Risks**:
  - Username drift vs `passwd` can trigger account DB integrity errors that mask test intent.
- **Study notes**:
  - Uniform aging values indicate this file is fixture boilerplate, not the main variable under test.

### FILE: `sources/base-system/shadow/tests/usertools/61_userdel_del_homedir_with_symlinks/data/userdel.err`

- **Purpose**: Expected stderr output fixture for this test case.
- **Important symbols/configuration**:
  - Exact message: `userdel: foo mail spool (/var/mail/foo) not found`.
  - Encodes account name (`foo`) and path (`/var/mail/foo`) as assertion-critical literals.
- **Dependencies**:
  - Coupled to `userdel` diagnostics format and localization settings (assumes English/stable wording).
- **Integration role**:
  - Golden-output oracle verifying error-path behavior during deletion workflow.
- **Risks**:
  - Message text brittleness across versions can break test even if semantics remain correct.
- **Study notes**:
  - Implies test expects graceful handling when mail spool is missing, likely alongside symlink-home deletion checks in the broader case.

