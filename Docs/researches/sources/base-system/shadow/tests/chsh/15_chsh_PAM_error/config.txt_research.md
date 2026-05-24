# Research: sources/base-system/shadow/tests/chsh/15_chsh_PAM_error/config.txt

Source group: `group-004824-8142dc4f6d53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chsh/15_chsh_PAM_error/chsh.test`

**Purpose**
- Negative test for `chsh`: verifies behavior when PAM configuration is missing/invalid.
- Ensures `chsh` fails safely, emits expected error text, and does not mutate account databases.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failures.
- Imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle helpers: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
- Cleanup/failure guard:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
  - Reset to success path at end via `trap '' 0`.
- Fault injection:
  - `rm -f /etc/pam.d/chsh /etc/pam.d/other`
- Assertion targets:
  - Exit status must be `1`.
  - `tmp/chsh.err` must match `data/chsh.err` via `diff -au`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match saved configs using `../../common/compare_file.pl`.

**Dependencies**
- Runtime tools: `sh`, `rm`, `diff`, `cat`, `test`.
- Test harness scripts in `../../common/`.
- Perl helper `compare_file.pl`.
- System files under `/etc` and PAM directory `/etc/pam.d`.
- Expected output fixture: `data/chsh.err`.

**Integration role**
- Part of `shadow` `chsh` test suite; validates PAM error-path contract.
- Guards against regressions where `chsh` might proceed/change files when PAM stack is broken.

**Risks / fragility**
- Hard-coded expectation of status `1` and exact stderr text; distro/PAM/library wording changes can break test.
- Deletes `/etc/pam.d/chsh` and `/etc/pam.d/other`; relies on robust `restore_config` and privileged, isolated test environment.
- Uses global system state, so parallel test execution could conflict.

**Study notes**
- The test intentionally uses `chsh -s /bin/bash bin` and captures stderr only (`2>tmp/chsh.err`).
- The `&& exit 1 || { status=$?; }` pattern forces failure if `chsh` unexpectedly succeeds.
- Primary invariants: failure is explicit and no account DB side effects occur.

---

## `sources/base-system/shadow/tests/chsh/15_chsh_PAM_error/config.txt`

**Purpose**
- Placeholder/metadata file for the test directory.

**Important symbols / configuration**
- File is empty (no configuration present).

**Dependencies**
- None visible from contents.

**Integration role**
- Likely structural/conventional in test layout; no direct runtime effect can be inferred from this file alone.

**Risks / fragility**
- Empty file provides no explicit guidance; behavior depends entirely on external harness conventions.

**Study notes**
- No analyzable logic here; only confirm emptiness and treat as non-functional unless referenced elsewhere.

