# Research: sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/usermod.test

Source group: `group-008200-962f6f7073d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/config.txt`

- **Purpose**: Declares precondition for the test scenario: user `foo` must already exist with `UID 1000`.
- **Important symbols/config**:
  - `user foo exists, UID 1000`: baseline identity state before running `usermod -u`.
- **Dependencies**:
  - Depends on the test harness/parser that reads this config format.
  - Depends on system account database being mutable in test environment.
- **Integration role**:
  - Seeds deterministic initial state so the test can verify UID transition and mailbox ownership updates.
- **Risks**:
  - If `foo` is absent or UID differs, test behavior and expected fixtures become invalid.
  - Any external user-management process changing `foo` can cause flaky results.
- **Study notes**:
  - This file is minimal but critical: it ties fixture expectations (`data/passwd`, mailbox perms) to a fixed starting UID.

## `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/usermod.test`

- **Purpose**: End-to-end regression test verifying `usermod -u` updates user UID and correctly handles mailbox ownership/path expectations under default maildir behavior.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `save_config`, `change_config`, `restore_config`: harness lifecycle for `/etc/*` test isolation.
  - `trap '... restore_config; rm -f /var/mail/foo' 0`: cleanup + failure logging on exit.
  - Core action: `usermod -u 4242 foo`.
  - Validation:
    - `compare_file.pl` against expected `passwd`, `group`, `shadow`, `gshadow`.
    - mailbox existence check: `test -f /var/mail/foo`.
    - permission/owner check via `stat --printf ...` diffed against `data/mailbox.perms`.
- **Dependencies**:
  - Common harness scripts: `../../../common/config.sh`, `../../../common/log.sh`, `compare_file.pl`.
  - System tools: `touch`, `chown`, `usermod`, `stat`, `diff`, `sort`, `rm`.
  - Filesystem/mail setup: writable `/var/mail`, group `mail`, existing user `foo`.
- **Integration role**:
  - Validates interaction between account DB mutation and mailbox file metadata, not just passwd entry changes.
  - Helps ensure `usermod` behavior remains consistent with expected distro/mail spool conventions.
- **Risks**:
  - Test mutates real `/var/mail/foo`; unsuitable without proper sandbox/container isolation.
  - Assumes `mail` group exists and `stat --printf` GNU semantics; portability risk.
  - Uses fixed UID target (`4242`), which can collide in non-isolated environments.
- **Study notes**:
  - The test checks both identity database correctness and side-effect correctness (mailbox owner/group/mode), making it a stronger behavioral regression case than simple file-diff-only tests.


