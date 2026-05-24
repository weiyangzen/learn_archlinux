# Research: sources/base-system/shadow/tests/convtools/27_pwunconv_usage/pwunconv.test

Source group: `group-005105-d46f6037b649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/27_pwunconv_usage/config.txt`

### Purpose
Defines the synthetic account/group scenario used by the `pwunconv` usage-message test. It documents intended identities and split group metadata placement across `/etc/group` vs `/etc/gshadow`.

### Important symbols / configuration
- Commented credentials:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
  - “no testsuite password” note indicates this case is not focused on auth success paths.
- Group topology for `foo`:
  - Member only in `/etc/group`: `users`
  - Member only in `/etc/gshadow`: `tty`
  - Member in normal group: `floppy`
  - Admin only: `disk`
  - Admin + member: `fax`
  - Admin + member only in `/etc/gshadow`: `cdrom`

### Dependencies
- Consumed indirectly by the harness (`change_config`/fixture setup) in common test infrastructure.
- Relies on test fixture files under `config/etc/*` to encode these statements concretely.

### Integration role
Provides a nontrivial group-state fixture to prove `pwunconv -h` does not mutate passwd/group/shadow/gshadow data, even with inconsistent split metadata.

### Risks
- This file is descriptive prose, not executable validation; drift can occur if `config/etc/*` no longer matches these statements.
- Password comments may become stale if fixture hashes/plaintext mapping changes.

### Study notes
- Good edge-case matrix for `/etc/group` and `/etc/gshadow` divergence.
- Useful reference when investigating convtools behavior around admin/member semantics.

---

## FILE: `sources/base-system/shadow/tests/convtools/27_pwunconv_usage/pwunconv.test`

### Purpose
Shell test that verifies `pwunconv` can print usage help and leaves account database files unchanged.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- Test harness imports:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
  - `change_config`
  - run `pwunconv -h > tmp/usage.out`
  - `diff -au data/usage.out tmp/usage.out`
  - compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`
  - success logging + `restore_config` + clear trap
- Notable string mismatch: log says `pwunconv -Z`, but command actually runs `-h`.

### Dependencies
- External binary: `pwunconv`.
- Common helpers: `config.sh`, `log.sh`, `compare_file.pl`.
- Fixture/expected artifacts: `data/usage.out`, `config/etc/*`, writable `tmp/`.

### Integration role
Acts as a regression guard in shadow’s convtools tests:
- CLI contract: help output remains expected.
- Safety contract: help invocation must not modify system account files in the test sandbox.

### Risks
- Help output comparison is brittle across wording/format changes (localization/version-dependent text).
- Apparent typo (`-Z` vs `-h`) can confuse diagnosis/log parsing.
- Test correctness depends heavily on common harness behavior (`save_config/change_config/restore_config`), which is not visible here.

### Study notes
- This is a “read-only behavior” test despite invoking a conversion tool.
- Trap-on-exit failure handling is robust, but success path manually clears trap to avoid false failure logging.

