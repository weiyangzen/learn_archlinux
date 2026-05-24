# Research: sources/base-system/shadow/tests/usertools/usermod/22_usermod_usage_rename_invalid_username/usermod.test

Source group: `group-008098-be153b240f31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/22_usermod_usage_rename_invalid_username/config.txt`

- **Purpose:** Defines the fixture account/group state used by this test case before `usermod` is executed.
- **Important symbols/configuration:**  
  `user foo` is intentionally spread across multiple group membership/admin edge cases, including entries present only in `/etc/group` or only in `/etc/gshadow` (`users`, `tty`, `cdrom` notes). This stresses consistency checks across account databases.
- **Dependencies:** Consumed by the shared test harness (`save_config`/`change_config`/`restore_config`) to materialize `config/etc/*` files during test setup.
- **Integration role:** Baseline state for verifying a failed rename operation does not mutate `passwd/group/shadow/gshadow`.
- **Risks:** If fixture semantics differ from actual parser behavior (especially “only in” split entries), failures may reflect fixture drift rather than `usermod` regression.
- **Study notes:** This fixture is not about successful rename behavior; it is designed to maximize “no side effects on failure” confidence across all account DB files.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/22_usermod_usage_rename_invalid_username/usermod.test`

- **Purpose:** Validates that `usermod` rejects an invalid target username during rename and returns the expected error contract.
- **Important symbols/configuration:**  
  Uses `usermod -l 2:bar foo` (invalid new login), expects exit status `3`, and exact stderr match against `data/usage.out` via `diff -au`. Uses `set -e` with guarded failure capture (`&& exit 1 || { status=$?; }`).
- **Dependencies:**  
  Sources `../../../common/config.sh` and `../../../common/log.sh`; relies on helper functions `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`; uses `../../../common/compare_file.pl` for post-check integrity of `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Integration role:** Negative CLI-validation test in Shadow’s `usertools/usermod` suite, asserting both user-facing diagnostics and state immutability after invalid input.
- **Risks:**  
  Exact usage-output diff is brittle across wording/format changes (localization/help text updates). Exit code expectation (`3`) is also a strict ABI assumption.  
  The printed message says `2bar` while command uses `2:bar`; this is likely harmless but can confuse maintenance/readability.
- **Study notes:**  
  This is a contract test for error-path behavior: reject invalid name, emit stable usage text, and leave account DB untouched.  
  Trap-based restore on exit ensures environment cleanup even on assertion failure.

