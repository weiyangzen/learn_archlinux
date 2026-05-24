# Research: sources/base-system/shadow/tests/passwd/13_passwd_--warndays_root/passwd.test

Source group: `group-006871-49629126f123`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/13_passwd_--warndays_root/passwd.test`

### Purpose
Validates that `root` can run `passwd --warndays 10 foo` and that only expected account database changes occur, with expected command output.

### Important symbols / configuration
- `set -e`: aborts on first failing command.
- `log_start`, `log_status` (from `../../common/log.sh`): test lifecycle logging.
- `save_config`, `change_config`, `restore_config` (from `../../common/config.sh`): fixture setup/teardown for `/etc/*` files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: fail-safe cleanup on any exit until explicitly cleared.
- Core assertion flow:
  - Run: `passwd --warndays 10 foo > tmp/passwd.out`
  - Output check: `diff -au data/passwd.out tmp/passwd.out`
  - File integrity checks via `../../common/compare_file.pl`:
    - `/etc/passwd` vs `config/etc/passwd` (unchanged)
    - `/etc/group` vs `config/etc/group` (unchanged)
    - `/etc/shadow` vs `data/shadow` (expected update)
    - `/etc/gshadow` vs `config/etc/gshadow` (unchanged)

### Dependencies
- Shell helpers: `../../common/config.sh`, `../../common/log.sh`
- Comparator: `../../common/compare_file.pl`
- Fixtures: `data/passwd.out`, `data/shadow`, `config/etc/{passwd,group,gshadow}`
- System command: `passwd` supporting `--warndays`
- Writable test workspace (`tmp/`) and ability to manipulate `/etc/*` via harness.

### Integration role
This is a root-privileged behavioral test in the `shadow` `passwd` test suite, specifically covering warning-days metadata update behavior and regression-checking surrounding account database files.

### Risks / fragility
- Output diff can be locale/version-sensitive (`passwd` message text drift).
- Assumes user `foo` exists in the prepared fixture state.
- Requires strict harness control over `/etc`; running outside harness may be unsafe.
- Trap-on-exit defaults to FAILURE unless normal-success path clears it (`trap '' 0`).

### Study notes
- Review `../../common/config.sh` to understand how `/etc` is redirected/snapshotted.
- Compare with neighboring `passwd` tests to map option coverage and shared expectations.
- Inspect `data/shadow` delta to see exactly which shadow field `--warndays` updates.

