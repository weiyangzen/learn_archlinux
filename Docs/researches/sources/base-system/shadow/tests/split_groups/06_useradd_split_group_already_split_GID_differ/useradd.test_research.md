# Research: sources/base-system/shadow/tests/split_groups/06_useradd_split_group_already_split_GID_differ/useradd.test

Source group: `group-006924-9c013ad34267`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/split_groups/06_useradd_split_group_already_split_GID_differ/config.txt`
- **Purpose:** Declares the test fixture scenario for a split-groups edge case: existing user `foo` is in group `users`, with comments indicating known passwords for test accounts.
- **Important symbols/configuration:**  
  - `# root password: rootF00barbaz` and `# myuser password: myuserF00barbaz` are fixture metadata (not executable config).  
  - `user foo, in group users` defines initial account/group state expected before running the test.
- **Dependencies:** Consumed indirectly by the test harness setup (`change_config` in shared scripts) to materialize `/etc/*` fixture files.
- **Integration role:** Acts as human-readable fixture intent for this case directory, helping align expected `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` snapshots.
- **Risks:** Comments can drift from actual fixture files if not kept synchronized; password hints in repo may be acceptable for tests but are sensitive in non-test contexts.
- **Study notes:** This file is descriptive; authoritative expected outcomes are in `config/etc/*` and `data/useradd.err` referenced by the shell test.

### `sources/base-system/shadow/tests/split_groups/06_useradd_split_group_already_split_GID_differ/useradd.test`
- **Purpose:** Negative test for `useradd` when adding a user to group `foo` where group entries are already split with differing GIDs; verifies command fails and system account files remain unchanged.
- **Important symbols/configuration:**  
  - `set -e` enforces immediate failure on unexpected command errors.  
  - Sources `../../common/config.sh` and `../../common/log.sh` for fixture management and logging.  
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` guarantees cleanup and failure logging on exit.  
  - Core action: `useradd -G foo foo4` expected to fail.  
  - Expected exit status: `10` (`test "$status" = "10"`).  
  - Error output must match `data/useradd.err` via `diff -au`.  
  - Postcondition checks compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` with fixture baselines using `../../common/compare_file.pl`.
- **Dependencies:** POSIX shell, `useradd`, `diff`, `cat`, Perl script `compare_file.pl`, and common harness scripts for config save/restore and logging.
- **Integration role:** Protects regression boundary in Shadow’s split-group handling by asserting both failure semantics (status/message) and no side effects on account databases.
- **Risks:**  
  - Exit code `10` is implementation-specific; upstream code changes could break test semantics even if behavior is acceptable.  
  - Byte-for-byte stderr diff is brittle to wording/format changes.  
  - Requires deterministic fixture state; harness misconfiguration could produce false positives/negatives.
- **Study notes:** Key behavior under test is transactional safety: failed `useradd` must not mutate any `/etc` account files.

