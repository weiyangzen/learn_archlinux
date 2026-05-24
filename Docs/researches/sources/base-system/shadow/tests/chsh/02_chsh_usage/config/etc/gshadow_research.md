# Research: sources/base-system/shadow/tests/chsh/02_chsh_usage/config/etc/gshadow

Source group: `group-004785-c04108e9a35c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/chsh/02_chsh_usage/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chsh/02_chsh_usage/config/etc/group)
- **Purpose**: Empty baseline fixture for `/etc/group` in the `02_chsh_usage` test; used to assert `chsh -h` causes no group-database side effects.
- **Important symbols/config**: None (0-byte file; no group entries, no placeholders).
- **Dependencies**: Copied into live `/etc/group` by `change_config()` in [`common/config.sh`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/common/config.sh), then compared by [`common/compare_file.pl`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/common/compare_file.pl) from [`chsh.test`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chsh/02_chsh_usage/chsh.test).
- **Integration role**: Part of a four-file “no mutation” checkpoint after help/usage invocation.
- **Risks**: Empty fixture means the test environment temporarily has no group entries; this is brittle if future `chsh -h` paths begin touching NSS/group lookups.
- **Study notes**: Treat as a negative-control artifact, not real system data.

### [sources/base-system/shadow/tests/chsh/02_chsh_usage/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chsh/02_chsh_usage/config/etc/gshadow)
- **Purpose**: Empty expected state for `/etc/gshadow` while validating usage output behavior only.
- **Important symbols/config**: None (no secure group-password records).
- **Dependencies**: Same harness flow as above: `save_config`/`change_config`/`restore_config` in `config.sh`, equality check via `compare_file.pl`.
- **Integration role**: Guards against accidental writes to privileged group-shadow storage during `chsh -h`.
- **Risks**: Any platform logic that auto-creates/defaults `gshadow` content would break this strict empty comparison.
- **Study notes**: Confirms test intent is “CLI usage path must be read-only,” including shadow-adjacent files.

### [sources/base-system/shadow/tests/chsh/02_chsh_usage/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chsh/02_chsh_usage/config/etc/passwd)
- **Purpose**: Empty fixture for `/etc/passwd` to prove `chsh -h` does not modify account records.
- **Important symbols/config**: None (no users, no shell fields, no token substitution markers like `@PASS_*@`).
- **Dependencies**: Applied directly to `/etc/passwd` by `change_config()`; compared post-run in `chsh.test` using `compare_file.pl`.
- **Integration role**: Core immutability check for the file `chsh` would normally edit in non-usage modes.
- **Risks**: Most sensitive fixture in this set; an empty `/etc/passwd` can destabilize unrelated runtime behavior if test isolation is imperfect.
- **Study notes**: This file is the strongest signal that test 02 targets argument/help handling only, not user-management logic.

### [sources/base-system/shadow/tests/chsh/02_chsh_usage/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chsh/02_chsh_usage/config/etc/shadow)
- **Purpose**: Empty baseline for `/etc/shadow` during usage-message test execution.
- **Important symbols/config**: None (no hashes, aging fields, or placeholder directives).
- **Dependencies**: Managed by common config harness and compared byte-for-byte by `compare_file.pl`.
- **Integration role**: Completes the quartet of auth/account database invariants checked after `chsh -h`.
- **Risks**: If `chsh` or PAM initialization evolves to require shadow lookups even for help mode, this test may fail for environment reasons rather than regression in usage text.
- **Study notes**: Together with empty `passwd`, this verifies strict “no authentication-state mutation” semantics for help invocation.

