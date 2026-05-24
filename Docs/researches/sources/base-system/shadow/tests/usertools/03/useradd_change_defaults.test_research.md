# Research: sources/base-system/shadow/tests/usertools/03/useradd_change_defaults.test

Source group: `group-007318-bc34cf1ab8bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/03/config.txt`
### Purpose
Defines credential notes for this test fixture set.

### Important symbols/configuration
- Commented metadata only:
  - “no testsuite password”
  - `root` password note
  - `myuser` password note
- No executable settings in this file.

### Dependencies
- None directly; likely consumed as human/readme context for this test directory.

### Integration role
Acts as fixture documentation for test environment expectations around accounts/passwords.

### Risks
- Secrets-like values are present (even if likely test-only). If reused outside isolated test env, could be unsafe.

### Study notes
- Treat as context, not runtime config.
- Verify whether surrounding harness parses this file or if it is purely informational.

---

## `sources/base-system/shadow/tests/usertools/03/useradd_change_defaults.test`
### Purpose
Validates that `useradd -D` correctly updates all default values and persists them in `/etc/default/useradd`.

### Important symbols/configuration
- `set -e`: aborts on first failing command.
- `cd $(dirname $0)`: runs relative to test file location.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Test lifecycle:
  - `log_start ...`
  - `save_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure
  - `change_config`
- Core action:
  - `useradd -D -b /var/tmp -e 1979-11-24 -f 12 -g 1 -s /usr/bin/foobar`
- Verification:
  - `diff -au useradd_change_defaults/useradd.default /etc/default/useradd`
- Success path:
  - `log_status ... "SUCCESS"`
  - `restore_config`
  - `trap '' 0` (disable failure trap after clean exit)

### Dependencies
- System tools: `useradd`, `diff`, POSIX shell.
- Test harness functions from `config.sh` and `log.sh`.
- Expected baseline file: `useradd_change_defaults/useradd.default`.
- Write access to `/etc/default/useradd` (typically root-required).

### Integration role
This is a stateful integration test for `shadow` user tools defaults handling, asserting exact file output after default mutation.

### Risks
- Host mutation risk: touches real `/etc/default/useradd`; cleanup must work reliably.
- Brittle exact-match check: formatting/order changes can fail test even if semantics are correct.
- Environment sensitivity: requires privileges and compatible `useradd` behavior/date parsing.

### Study notes
- Key behavior under test is persistence format, not just command exit status.
- Review helper scripts to understand isolation guarantees (`save_config`/`restore_config` scope).

