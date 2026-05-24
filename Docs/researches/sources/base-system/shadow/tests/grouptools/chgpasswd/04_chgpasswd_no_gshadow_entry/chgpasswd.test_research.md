# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/04_chgpasswd_no_gshadow_entry/chgpasswd.test

Source group: `group-005665-0365996a7798`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/04_chgpasswd_no_gshadow_entry/chgpasswd.test`

### Purpose
Regression-style shell test for `chgpasswd` behavior when group passwords are changed but corresponding `gshadow` entries are absent. It verifies expected updates are applied to `/etc/group` while unrelated auth files remain unchanged.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `cd $(dirname $0)`: run relative to test directory.
- Sourced helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Logging lifecycle:
  - `log_start ...`
  - `log_status ... "FAILURE"` in trap
  - `log_status ... "SUCCESS"` on pass
- Environment mutation controls:
  - `save_config`
  - `change_config`
  - `restore_config`
- Safety trap:
  - `trap '... restore_config' 0` ensures cleanup on exit/failure.
- Test stimulus:
  - `echo 'nogroup:test\ndisk:test2' | chgpasswd`
- Assertions via `compare_file.pl`:
  - `config/etc/passwd` vs `/etc/passwd`
  - `data/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`

### Dependencies
- Runtime tools: `/bin/sh`, `chgpasswd`, Perl interpreter for `compare_file.pl`.
- Shared test infrastructure under `tests/common/` (`config.sh`, `log.sh`, `compare_file.pl`).
- Fixture files under local `config/` and `data/`.

### Integration role
Part of the Shadow suite’s `grouptools/chgpasswd` tests. It validates a specific edge case (missing `gshadow` entries) to prevent regressions in group-password update logic and file-touch behavior across passwd/group/shadow/gshadow files.

### Risks / fragility
- Requires privileged or sandboxed test environment able to manipulate `/etc/*` (via harness setup).
- Strong dependence on fixture correctness; stale fixture data can produce false failures.
- Assumes deterministic file formatting/content for byte-level compare.

### Study notes
- Key invariant: only `/etc/group` should reflect password changes here; `/etc/passwd` and `/etc/shadow` are expected unchanged.
- `data/gshadow` expected output is central for understanding how absence of entries is handled.
- The trap pattern shows standard cleanup discipline in this test suite; useful template for nearby tests.

