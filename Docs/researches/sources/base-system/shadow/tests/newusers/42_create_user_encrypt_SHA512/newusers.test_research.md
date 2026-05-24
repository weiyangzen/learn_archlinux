# Research: sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/newusers.test

Source group: `group-006755-39a910cb5d3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/config.txt`

### Purpose
Empty file in this work item; no inline configuration or notes are defined here.

### Important symbols / configuration
None in-file (0 bytes).

### Dependencies
No direct runtime behavior from this file itself. Any effect would come from external harness logic that may look for `config.txt` by convention (not shown in this snippet).

### Integration role
Acts as a placeholder artifact in the test case directory structure.

### Risks
- Easy to misread as “missing config” versus intentional empty placeholder.
- If harness behavior depends on non-empty content, this file currently provides no guardrails/documentation.

### Study notes
- Actual effective test config for this case comes from `config/` and `data/`, not `config.txt`.

---

## FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512/newusers.test`

### Purpose
End-to-end test verifying `newusers` can create users with SHA-512-encrypted passwords (`newusers -c SHA512 ...`) and produce expected `passwd/group/shadow/gshadow` state.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- `save_config`, `change_config`, `restore_config` (from `../../common/config.sh`): snapshot/override/restore system account files under `/etc`.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: on script exit, mark failure and restore unless explicitly cleared.
- `newusers -c SHA512 data/newusers.list`: core behavior under test.
- `../../common/compare_file.pl data/* /etc/*`: template-aware file comparison. Supports tokens like `@PASS_SHA512 ...@` and `@TODAY@` (resolved dynamically and hash-verified).

### Dependencies
- Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
- Comparator: `../../common/compare_file.pl`.
- System tools/accounts stack: `newusers`, writable `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Comparator internals require crypto helpers (`mkpasswd` for SHA-512 checks).

### Integration role
One scenario in the `shadow` test suite’s `newusers` matrix (`42_create_user_encrypt_SHA512`) validating algorithm-specific password handling against fixture outputs in `data/`.

### Risks
- Test mutates live `/etc/*`; safe execution depends on isolated/chrooted CI environment.
- External tool availability (`newusers`, `mkpasswd`) is assumed.
- `set -e` + trap is robust, but abrupt environment issues can still leave partial side effects if restore paths fail.

### Study notes
- `data/newusers.list` defines user `foo` with plaintext `fooPass`.
- Expected shadow entry uses `@PASS_SHA512 fooPass@` token, so comparison validates both structure and crypt hash correctness rather than fixed hash text.
- Success path explicitly logs `SUCCESS`, restores config, then disables exit trap (`trap '' 0`) to avoid false failure log.

