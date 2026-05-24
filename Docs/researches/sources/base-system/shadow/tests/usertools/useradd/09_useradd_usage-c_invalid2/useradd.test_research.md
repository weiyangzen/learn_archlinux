# Research: sources/base-system/shadow/tests/usertools/useradd/09_useradd_usage-c_invalid2/useradd.test

Source group: `group-007729-8c0fd79e9b14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/09_useradd_usage-c_invalid2/config.txt`

### Purpose
Defines the pre-test account/group fixture state for this test case, especially edge-case group membership/admin placement across `/etc/group` and `/etc/gshadow`.

### Important symbols/configuration
- Commented credentials indicate expected test environment defaults:
  - root password marker
  - `myuser` password marker
- `user foo` is intentionally distributed across group metadata:
  - member in `users` only via `/etc/group`
  - member in `tty` only via `/etc/gshadow`
  - member in `floppy`
  - admin of `disk`
  - admin+member of `fax`
  - admin+member of `cdrom` only via `/etc/gshadow`

### Dependencies
- Consumed indirectly by test harness setup (`change_config` / restore flow) to build expected `/etc/*` baselines.

### Integration role
Acts as fixture documentation and/or source material for generated `config/etc/*` files used by `compare_file.pl` checks after `useradd` invocation.

### Risks
- Fixture complexity (intentional `/etc/group` vs `/etc/gshadow` asymmetry) can make failures hard to interpret if setup scripts drift.
- Password comments are informational only; if operators assume they are enforced, debugging may be misleading.

### Study notes
- This config is designed to catch unintended side effects in account/group databases, not just command exit behavior.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/09_useradd_usage-c_invalid2/useradd.test`

### Purpose
Validates that `useradd` rejects an invalid `-c` argument containing a newline and:
1. returns exit status `3`
2. prints the expected usage/error output
3. does not modify passwd/group/shadow/gshadow files

### Important symbols/configuration
- `set -e`: strict failure behavior.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `restore_config` / `change_config`: harness-managed system file staging.
- `trap '...FAILURE...restore_config' 0`: cleanup on any premature exit.
- Core action:
  - `useradd -c 'comm\nent' nobody 2>tmp/usage.out`
  - expects failure; captures `$status`; asserts `status == 3`.
- Output oracle: `diff -au data/usage.out tmp/usage.out`.
- State integrity checks:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - same for `group`, `shadow`, `gshadow`.

### Dependencies
- `../../../common/config.sh`
- `../../../common/log.sh`
- `../../../common/compare_file.pl`
- Expected file: `data/usage.out`
- Writable `tmp/` directory

### Integration role
This is a regression/contract test in Shadow’s `usertools/useradd` suite ensuring invalid CLI parsing is stable and side-effect-free.

### Risks
- Exit code `3` and exact usage text are tightly coupled to implementation/version; benign upstream wording/code changes can break test.
- Newline handling in single-quoted shell strings may expose portability nuances across shells/environments (though script uses `/bin/sh`).

### Study notes
- The test is strong because it combines behavioral assertion (error path) with filesystem immutability checks.
- If this test fails, classify quickly: parser/exit-code change vs message formatting drift vs unintended file mutation.

