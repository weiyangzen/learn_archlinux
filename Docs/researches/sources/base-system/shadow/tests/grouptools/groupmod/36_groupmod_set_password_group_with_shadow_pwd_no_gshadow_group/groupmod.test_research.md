# Research: sources/base-system/shadow/tests/grouptools/groupmod/36_groupmod_set_password_group_with_shadow_pwd_no_gshadow_group/groupmod.test

Source group: `group-006293-977b975832d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/36_groupmod_set_password_group_with_shadow_pwd_no_gshadow_group/config.txt`

### Purpose
Defines the initial test fixture state for a single group entry:
- group `foo`
- `GID 1000`

### Important symbols / configuration
- `foo`: target group modified by the test.
- `GID 1000`: stable identifier used to match expected output after mutation.

### Dependencies
- Consumed by the Shadow test harness helpers (via `change_config` flow in common scripts) to materialize `/etc/group` test state.

### Integration role
Provides the minimal starting group dataset for scenario `groupmod -p ...` when testing behavior without a usable `gshadow` fixture.

### Risks
- Very sparse fixture can hide edge cases (members, existing passwords, multiple groups).
- Correctness depends on shared harness parsing rules for `config.txt`.

### Study notes
- This file is intentionally tiny: it isolates password-setting behavior on one group entry.


## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/36_groupmod_set_password_group_with_shadow_pwd_no_gshadow_group/groupmod.test`

### Purpose
End-to-end regression test that verifies `groupmod` can set a group password when the case is “no gshadow file”.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- `save_config` / `change_config` / `restore_config`: lifecycle of temporary `/etc/*` test files.
- `trap '...FAILURE...restore_config' 0`: ensures cleanup and failure logging on early exit.
- Core operation: `groupmod -p foopassw foo`.
- Validation commands:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - `compare_file.pl config/etc/group /etc/group`
  - `compare_file.pl config/etc/shadow /etc/shadow`
  - `compare_file.pl data/gshadow /etc/gshadow`

### Dependencies
- `../../../common/config.sh`
- `../../../common/log.sh`
- `../../../common/compare_file.pl`
- System tool under test: `groupmod`

### Integration role
Acts as one scenario in Shadow’s `grouptools/groupmod` suite, specifically guarding behavior when gshadow handling is absent/controlled and password changes must still produce expected file states.

### Risks
- Uses literal `foopassw`; interpretation of `-p` value may differ by implementation/build options.
- Tight expected-file comparisons are brittle if unrelated defaults/formatting change.
- Relies heavily on shared harness side effects (`change_config` content generation), which are not visible in this file.

### Study notes
- The test asserts no unintended changes to `/etc/passwd`, `/etc/shadow`, and `/etc/gshadow` beyond expected fixture outputs.
- Success path explicitly disables trap at end (`trap '' 0`) after manual restore, preventing double-restore.

