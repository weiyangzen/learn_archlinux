# Research: sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/config/etc/gshadow

Source group: `group-004788-41be421f02eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/config/etc/group`
- **Purpose:** Zero-byte fixture for `/etc/group` in the `chsh -Z` invalid-option usage test.
- **Important symbols/config:** None; file is intentionally empty.
- **Dependencies:** Loaded via `save_config`/`change_config`/`restore_config` in `tests/common/config.sh`; validated with `tests/common/compare_file.pl`.
- **Integration role:** `change_config` overwrites system `/etc/group` with this empty file before invoking `chsh -Z`; post-run diff checks confirm no mutation from `chsh`.
- **Risks:** Test assumes option parsing exits before any real group-database use. If future `chsh` behavior touches group data earlier, this fixture could cause unrelated failures.
- **Study notes:** This is a negative-path isolation tactic: empty auth/account files ensure the assertion is about CLI parsing and usage output, not account state.

### FILE: `sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/config/etc/gshadow`
- **Purpose:** Zero-byte fixture for `/etc/gshadow` in the same invalid-option usage scenario.
- **Important symbols/config:** None; empty by design.
- **Dependencies:** Same harness path: `config.sh` copy/restore lifecycle + `compare_file.pl` exact-content comparison.
- **Integration role:** Ensures `chsh -Z` does not write privileged group-shadow data while returning usage error (`status=2` in test script).
- **Risks:** Similar fragility if pre-parse code starts validating/reading gshadow under this test setup.
- **Study notes:** Works as a “no side effects” sentinel rather than a realistic system state.

### FILE: `sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/config/etc/passwd`
- **Purpose:** Zero-byte fixture for `/etc/passwd`.
- **Important symbols/config:** None.
- **Dependencies:** Managed by `config.sh`; compared byte-for-byte through `compare_file.pl`.
- **Integration role:** Critical for proving invalid option handling is independent of user database parsing; `/etc/passwd` remains exactly empty before/after.
- **Risks:** If `chsh` ever performs user lookup before option rejection, this fixture may produce different stderr/exit behavior and break test intent.
- **Study notes:** Tightens test scope to argument parser + usage text (`data/usage.out`) by removing normal account context.

### FILE: `sources/base-system/shadow/tests/chsh/03_chsh_usage_invalid_option/config/etc/shadow`
- **Purpose:** Zero-byte fixture for `/etc/shadow`.
- **Important symbols/config:** None.
- **Dependencies:** Same config lifecycle and comparison tooling as above.
- **Integration role:** Verifies no shadow-password file writes/changes occur in invalid-option path.
- **Risks:** Any future early shadow access in `chsh` could make this test fail for setup reasons, not parser regressions.
- **Study notes:** Together with empty `passwd/group/gshadow`, this file confirms the test is focused on pure usage-error behavior and side-effect absence.

