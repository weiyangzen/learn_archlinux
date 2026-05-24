# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/chpasswd.test

Source group: `group-007570-d2f4ec2e04fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/chpasswd.test`

### Purpose
Validates `chpasswd` behavior in a PAM-backed test scenario when target users (`nobody`, `lp`) lack shadow entries: password changes should be reflected according to expected fixture outputs, with special attention to passwd/shadow handling differences.

### Important Symbols / Configuration
- `set -e`: aborts on first failing command.
- `log_start`, `log_status`: test lifecycle logging.
- `save_config` / `change_config` / `restore_config`: fixture/environment management from shared test helpers.
- `trap '... restore_config' 0`: guarantees cleanup and failure status on any early exit.
- Inline input to `chpasswd`:
  - `nobody:test`
  - `lp:test2`
- Verification targets via `compare_file.pl`:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

### Dependencies
- Shared scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Comparator utility:
  - `../../../common/compare_file.pl`
- System/tool dependencies:
  - `chpasswd`
  - writable test-controlled `/etc/{passwd,group,shadow,gshadow}` context established by `change_config`.

### Integration Role
Part of the `shadow` usertools regression suite, specifically the `chpasswd-PAM` path. It checks end-to-end file state after password updates and enforces fixture-expected outcomes for PAM mode in a no-shadow-entry case.

### Risks / Edge Cases
- Script itself documents behavior divergence:
  - PAM may create a shadow entry if `/etc/shadow` exists.
  - non-PAM variant may only update `/etc/passwd` and leave shadow unchanged.
- Fragile if fixture expectations (`data/shadow`, `config/etc/*`) drift from actual PAM behavior.
- Relies on proper cleanup trap; any helper malfunction could leak modified config state between tests.

### Study Notes
- This test is explicitly in `chpasswd-PAM`, so expected `shadow` state is central.
- The `FIXME` comment is a key signal of cross-build semantic differences and likely maintenance hotspot.
- Group/gshadow checks are invariance assertions (ensuring unrelated account DBs are unchanged).

