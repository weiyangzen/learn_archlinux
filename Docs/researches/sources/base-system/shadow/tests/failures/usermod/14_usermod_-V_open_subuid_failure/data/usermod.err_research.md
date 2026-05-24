# Research: sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/data/usermod.err

Source group: `group-005639-afcb9d11bcd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/data/usermod.err`

- **Purpose**
  - Captures expected stderr output for a negative `usermod` test where opening `/etc/subuid` fails.
  - Validates that `usermod` surfaces a clear user-facing error when subordinate UID data is unavailable.

- **Important symbols / configuration**
  - `open FAILURE /etc/subuid 2 ...`: indicates a forced/simulated `open()` failure on `/etc/subuid` with code `2` (commonly `ENOENT`).
  - `usermod: cannot open /etc/subuid`: expected CLI error message from `usermod`.

- **Dependencies**
  - Depends on `usermod` behavior in the shadow suite.
  - Depends on test harness facilities that inject or simulate syscall/file failures (implied by `open FAILURE ...` line format).
  - Depends on subordinate ID file path contract: `/etc/subuid`.

- **Integration role**
  - Acts as a golden-output artifact for this failure scenario.
  - Used by the surrounding test case to compare actual stderr with expected failure text.

- **Risks / fragility**
  - Error text is string-sensitive; small wording changes in `usermod` may break test expectations.
  - Platform/libc or localization differences could alter messages if locale is not fixed.
  - If errno formatting or failure-injection trace format changes, first line may become outdated.

- **Study notes**
  - This artifact confirms error handling, not recovery logic.
  - To fully understand behavior, pair with the test driver/setup files in the same case directory (not provided here).

