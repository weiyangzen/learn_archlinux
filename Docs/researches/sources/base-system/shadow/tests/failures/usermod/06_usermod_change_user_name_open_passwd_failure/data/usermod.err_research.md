# Research: sources/base-system/shadow/tests/failures/usermod/06_usermod_change_user_name_open_passwd_failure/data/usermod.err

Source group: `group-005607-1c3fa8792cb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/usermod/06_usermod_change_user_name_open_passwd_failure/data/usermod.err`

**Purpose**  
Golden stderr fixture for a negative `usermod` test case. It captures the expected error output when `usermod` fails to open `/etc/passwd`.

**Important symbols / configuration cues**  
- `open FAILURE /etc/passwd 2 ...`  
  - Indicates a forced/intercepted `open` failure on `/etc/passwd` with code `2` (commonly `ENOENT`).
- `usermod: cannot open /etc/passwd`  
  - User-facing error line expected from `usermod`.

**Dependencies**  
- Consumed by the surrounding test harness under `tests/failures/usermod/...`.
- Implicitly tied to libc/system errno semantics (`2`) and `usermod` stderr formatting.

**Integration role**  
- Acts as assertion data: test passes only if actual stderr matches this file (or expected pattern) when the passwd-open failure path is triggered.
- Validates error propagation from low-level open failure to user-visible CLI message.

**Risks / fragility**  
- Highly sensitive to message wording changes in `usermod`.
- Potential locale/i18n mismatch if tests are not forced to `C` locale.
- Errno text/format can vary if harness or wrapper behavior changes.

**Study notes**  
- Verify whether matching is exact or regex-based in the test driver.
- Check companion test inputs/hooks that inject `open` failure to confirm why errno `2` is expected specifically.
- If updating `usermod` diagnostics, update this fixture and related failure cases together.

