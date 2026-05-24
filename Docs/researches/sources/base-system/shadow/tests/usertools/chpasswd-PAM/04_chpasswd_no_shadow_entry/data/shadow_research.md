# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/data/shadow

Source group: `group-007573-f3005d6d71f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/data/shadow`

**Purpose**  
Template `/etc/shadow` fixture for a `chpasswd` + PAM test case (`04_chpasswd_no_shadow_entry`). It provides baseline account password-aging state and password hash/lock states used during test execution.

**Important symbols / configuration**  
- Standard shadow fields are present: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- Placeholder tokens: `@PASS_DES ...@` and `@TODAY@` indicate test-time substitution by the harness.
- Mixed password states are intentionally represented:
  - Real hash (`root:$1$...`) showing a valid stored password hash format.
  - Locked/system entries (`*`, `!`).
  - Substituted DES-style test hashes (`nobody`, `lp`) via `@PASS_DES ...@`.
- Aging policy values vary; most system users use `0:99999:7`, while `lp` leaves several trailing fields empty (`::::::` pattern).

**Dependencies**  
Relies on the shadow test framework’s templating/substitution logic for `@PASS_DES` and `@TODAY@`, and on `chpasswd`/PAM behavior under these account states.

**Integration role**  
Acts as input state for the test scenario; paired with other fixture files (likely passwd/group and test driver scripts) to validate how `chpasswd` behaves when a target user has missing or inconsistent shadow presence/state.

**Risks / edge cases**  
- If placeholder expansion fails, test semantics collapse (invalid shadow file content).
- The `lp` line’s sparse aging fields can trigger parser-path differences across implementations.
- Realistic but mixed lock/hash formats may hide which exact condition the case is asserting unless companion files are read.

**Study notes**  
- Cross-check this file with the case’s `passwd` fixture and test script to identify the exact “no shadow entry” target account.
- Confirm how `@PASS_DES` is rendered (algorithm and salt handling), since algorithm choice can affect PAM/chpasswd code paths.

