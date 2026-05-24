# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/chpasswd.test

Source group: `group-007566-153634068202`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/chpasswd.test`

### Purpose
Validates `chpasswd` behavior when `/etc/shadow` is missing: password updates should be written to `/etc/passwd` instead of creating/updating shadow data.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: runs relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging + lifecycle helpers:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Ensures restoration and failure logging on unexpected exit.
- Test actions:
  - `rm -f /etc/shadow`
  - Pipe two account password changes into `chpasswd`:
    - `nobody:test`
    - `lp:test2`
- Assertions via `compare_file.pl`:
  - `/etc/passwd` must match `data/passwd`
  - `/etc/group` unchanged (`config/etc/group`)
  - `/etc/gshadow` unchanged (`config/etc/gshadow`)
  - `/etc/shadow` must not exist (`test ! -f /etc/shadow`)

### Dependencies
- Runtime tools: `sh`, `rm`, `test`, `chpasswd`, Perl (`compare_file.pl`).
- Local fixture files:
  - `data/passwd`
  - `config/etc/group`
  - `config/etc/gshadow`
- Common harness scripts under `../../../common/`.

### Integration role
Part of Shadow’s PAM usertools test matrix. This case specifically covers a fallback/legacy path for password storage when shadow file support is absent, while checking no unintended group database mutations occur.

### Risks / fragility
- Requires a controlled test environment because it manipulates `/etc/*` account files.
- Assumes helper scripts correctly sandbox and restore system state.
- `set -e` + trap gives strong failure handling, but missed fixture drift can cause brittle golden-file comparisons.

### Study notes
- Core invariant: missing `/etc/shadow` should not cause creation of shadow; password hashes move to `/etc/passwd`.
- Good example of fixture-based system-file regression testing with strict pre/post state checks.


