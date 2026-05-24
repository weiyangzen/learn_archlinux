# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/chpasswd.test

Source group: `group-007658-8c24da19938c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/chpasswd.test`

### Purpose
Regression/integration test for `chpasswd -e` in a PAM test suite variant. It verifies behavior when target accounts lack shadow entries: password updates should be reflected in expected system account files.

### Important symbols and configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: runs relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging/lifecycle functions:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - ensures cleanup + failure logging on abnormal exit.
- Main action:
  - feeds two `user:hash` lines to `chpasswd -e`:
    - `nobody:test`
    - `lp:test2`
- Validation checks via `../../../common/compare_file.pl` against:
  - `/etc/passwd` vs `data/passwd`
  - `/etc/group` vs `config/etc/group`
  - `/etc/shadow` vs `data/shadow`
  - `/etc/gshadow` vs `config/etc/gshadow`

### Dependencies
- Runtime tools: POSIX shell, `chpasswd`, Perl script `compare_file.pl`.
- Test harness/common framework from `tests/common`.
- Writable test environment that can safely manipulate `/etc/{passwd,group,shadow,gshadow}` via harness config swapping.

### Integration role
Part of the `shadow` project’s usertools PAM test matrix; specifically documents and checks PAM-side semantics for missing shadow entries when using encrypted input (`-e`). It complements non-PAM behavior and guards expected file-level outcomes.

### Risks / fragility
- Commented behavioral divergence:
  - PAM may create a shadow entry if `/etc/shadow` exists.
  - non-PAM may update only `/etc/passwd`.
  This test is sensitive to PAM stack/module behavior and distro policy.
- Hard-coded expected fixture files (`data/*`, `config/etc/*`) can drift if upstream account defaults change.
- Direct system-file comparisons require strict isolation; unsafe outside controlled test sandbox/chroot.

### Study notes
- Key nuance is explicitly documented in the FIXME and is central to interpreting failures.
- Test verifies *all four* account DB files, not just password fields, to catch unintended side effects.
- Cleanup pattern (`trap` + explicit success path) is typical for this suite and worth reusing in related tests.

