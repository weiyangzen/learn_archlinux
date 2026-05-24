# Research: sources/base-system/shadow/tests/passwd/15_passwd_--expire_root/passwd.test

Source group: `group-006877-58b531facad2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/15_passwd_--expire_root/passwd.test`

### Purpose
Validates that `root` can run `passwd --expire foo` and that the operation:
- emits the expected CLI output (`tmp/passwd.out` vs `data/passwd.out`)
- only changes intended account database state (not `/etc/passwd`, `/etc/group`, `/etc/gshadow`; does change `/etc/shadow` to expected fixture)

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test harness for config snapshotting/restoration and logging.
- `save_config` / `restore_config`: preserves and restores system auth files around the test.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on script exit unless cleared.
- `change_config`: applies fixture/test environment before mutation.
- Golden files:
  - output expectation: `data/passwd.out`
  - shadow expectation: `data/shadow`
  - unchanged files from `config/etc/*`.

### Dependencies
- External command: `passwd` supporting `--expire`.
- Perl helper: `../../common/compare_file.pl`.
- Writable temp path: `tmp/passwd.out`.
- Privileged execution context (root-level behavior under test, system account DB access).

### Integration role
This is a scenario test in the `shadow` passwd test suite, focused on privileged expiration flow. It complements functional coverage by asserting both user-facing output and low-level file integrity of all relevant account DB files.

### Risks / fragility
- Output diff can fail on localization or distro-specific `passwd` message variations.
- Assumes deterministic `/etc/shadow` formatting/content after expiration.
- Uses real `/etc/*` paths; safety relies heavily on correctness of `change_config`/`restore_config`.
- Test user `foo` must exist in fixture setup; otherwise semantics differ/fail early.

### Study notes
- Key assertion pattern: “command output + full file-state invariants.”
- The script intentionally proves **no collateral edits** to non-shadow account files.
- Exit-trap strategy is standard harness safety: trap is disabled only after explicit success and restoration.

