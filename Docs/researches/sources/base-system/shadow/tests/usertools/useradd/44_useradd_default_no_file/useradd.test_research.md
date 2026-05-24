# Research: sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/useradd.test

Source group: `group-007869-302ff412d1cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/config.txt`

- **Purpose**
  - Human-readable fixture notes describing expected account/group state used by this test case setup.
  - Documents passwords and `foo`’s group/admin relationships across `/etc/group` and `/etc/gshadow`.

- **Important symbols / configuration**
  - Comments indicate no testsuite password, plus known root/myuser passwords.
  - Declares mixed membership/admin cases for user `foo`, including entries present only in one of group databases:
    - only in `/etc/group` (`users`)
    - only in `/etc/gshadow` (`tty`, and cdrom admin/member note)
    - normal/shared group/admin cases (`floppy`, `disk`, `fax`, `cdrom`)

- **Dependencies**
  - Relies on shadow’s group model (`/etc/group` + `/etc/gshadow`) and test harness conventions that consume these fixtures.

- **Integration role**
  - Serves as scenario documentation for the `44_useradd_default_no_file` test directory, helping interpret expected file comparisons in the shell test.

- **Risks / edge cases**
  - Divergence between comments and actual `config/etc/*` fixture files can mislead debugging.
  - “Only in one file” cases are fragile and can break if helper tooling auto-normalizes group/gshadow state.

- **Study notes**
  - Treat this file as intent/spec, not executable logic.
  - Cross-check against `config/etc/group` and `config/etc/gshadow` when investigating failures.

---

### `sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/useradd.test`

- **Purpose**
  - Verifies `useradd` behavior when `/etc/default/useradd` is missing: `useradd -D -b /toto` should recreate/update defaults file correctly without unintended passwd/group database changes.

- **Important symbols / configuration**
  - `set -e`: fail fast on command errors.
  - Harness imports:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle functions:
    - `save_config`, `change_config`, `restore_config`
    - `log_start`, `log_status`
  - Failure trap:
    - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Core assertions:
    - remove defaults file: `rm -f /etc/default/useradd`
    - set default base dir: `useradd -D -b /toto`
    - verify defaults file exact content: `diff -Nau data/useradd /etc/default/useradd`
    - verify account DBs unchanged via `compare_file.pl` for passwd/group/shadow/gshadow.

- **Dependencies**
  - Requires working `useradd` command and writable `/etc` in the test environment.
  - Depends on shared harness scripts and `compare_file.pl`.
  - Depends on local fixtures under `config/etc/*` and expected file `data/useradd`.

- **Integration role**
  - Regression test in shadow’s `usertools/useradd` suite for defaults-file creation semantics and no side effects on identity databases.

- **Risks / edge cases**
  - Highly environment-sensitive (touches real `/etc` paths; requires isolation/chroot/containerized test context).
  - `set -e` + trap-on-exit means partial failures still restore config, but diagnostics are limited to first failing command.
  - Assumes deterministic formatting/content of generated `/etc/default/useradd`; distro patches could cause false negatives.

- **Study notes**
  - Main behavior under test is **defaults persistence**, not user creation.
  - If failing at diff step, inspect `data/useradd` vs generated file first; if later failures occur, inspect fixture restore/change logic in `common/config.sh`.

