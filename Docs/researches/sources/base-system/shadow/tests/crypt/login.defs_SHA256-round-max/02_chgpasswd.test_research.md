# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/02_chgpasswd.test

Source group: `group-005146-1c4e42a273db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [01_chpasswd.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/01_chpasswd.test)

- **Purpose:** Verifies that `chpasswd` creates a user password hash using SHA-256 (`$5$`) with the configured max rounds (`rounds=7000`) in `/etc/shadow`, while ensuring other account DB files match expected fixtures.
- **Important symbols/configuration:**
  - `set -e`: fail fast on command errors.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports test harness helpers.
  - `save_config`, `change_config`, `restore_config`: snapshot/apply/revert system account config state.
  - `trap 'log_status ...; restore_config' 0`: EXIT cleanup and failure logging.
  - `echo nobody:test | chpasswd`: mutation under test.
  - `grep -q '^nobody:\$5\$rounds=7000\$' /etc/shadow`: core assertion for hash algorithm+rounds prefix.
- **Dependencies:** shell environment, `chpasswd`, `grep`, Perl helper `../../common/compare_file.pl`, and writable system auth files (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`).
- **Integration role:** Part of shadow’s crypt regression suite for `login.defs_SHA256-round-max`; validates policy propagation from config into password hashing behavior.
- **Risks:** Assumes deterministic full-file state via fixtures; sensitive to distro/account baseline differences. Requires elevated privileges and can be dangerous outside isolated test env. Username `nobody` may already exist, making behavior environment-dependent.
- **Study notes:** The test checks both structural correctness (full file compare) and semantic correctness (hash prefix). The explicit prefix match is stronger than checking only hash presence.

### FILE 2: [02_chgpasswd.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/02_chgpasswd.test)

- **Purpose:** Verifies that `chgpasswd` applies SHA-256 with `rounds=7000` for group passwords in `/etc/gshadow` under the same login.defs scenario.
- **Important symbols/configuration:**
  - Same harness pattern: `set -e`, `config.sh`, `log.sh`, `save/change/restore`, EXIT trap.
  - `echo nogroup:test | chgpasswd`: mutation under test.
  - Fixture checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, and expected `/etc/gshadow`.
  - `grep -q '^nogroup:\$5\$rounds=7000\$' /etc/gshadow`: key rounds assertion for group password hash.
- **Dependencies:** `chgpasswd`, `grep`, compare helper, and mutable `/etc/gshadow` plus related account files.
- **Integration role:** Companion test to `01_chpasswd.test`; covers group-password path so both user and group hashing obey the same SHA256 max-round policy.
- **Risks:** Same environment/privilege sensitivity as file 1. Group name `nogroup` can be pre-existing with distro-specific semantics, creating potential nondeterminism.
- **Study notes:** Together, the two scripts validate policy consistency across different tooling (`chpasswd` vs `chgpasswd`) and different target stores (`shadow` vs `gshadow`).

