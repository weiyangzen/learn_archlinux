# Research: sources/base-system/shadow/tests/subids/69_invalid_subuid_file3/config/etc/default/useradd

Source group: `group-007252-099975dd69df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/69_invalid_subuid_file3/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults inside Shadow’s `subids` test case `69_invalid_subuid_file3`.  
It provides a controlled `/etc/default/useradd` so tests run with known account-creation defaults instead of host-system defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`  
  Intentionally nonstandard shell path; likely used to verify behavior with unusual defaults.
- `GROUP=10`  
  Default primary group when `-n` is used (per comments).
- `HOME=/tmp`  
  Default home base directory.
- `INACTIVE=12`  
  Days after password expiry before disable.
- `EXPIRE=2007-12-02`  
  Default account expiry date (historical/past date).
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options.

### Dependencies
- Parsed by Shadow `useradd` logic (and possibly helper code in tests that stages config under `config/etc/default/useradd`).
- Semantics depend on how `useradd` honors `/etc/default/useradd` keys and CLI overrides.

### Integration role
- Lives under a test-specific config root, so it is part of scenario isolation for `subids` tests.
- Works with other fixture files in `69_invalid_subuid_file3` to reproduce a specific failure/validation path without relying on machine-local `/etc/default/useradd`.

### Risks / edge cases
- Nonexistent shell (`/bin/foobar`) and old `EXPIRE` date can cause account creation failures or warnings if test expectations drift.
- `GROUP=10` is distro-sensitive in meaning (comment mentions Debian users group), so tests must assert behavior, not host assumptions.
- If parser/format rules change in Shadow, these legacy-style key lines may stop matching expected outcomes.

### Study notes
- For this file alone, the strongest signal is deterministic test setup, not production defaults.
- To fully understand assertion intent, inspect the corresponding test driver and expected output for `69_invalid_subuid_file3` (not included here).

