# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/chpasswd.test

Source group: `group-007674-0ef52cda1670`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/chpasswd.test`

**Purpose**
- Regression test for `chpasswd -e` behavior when input contains at least one invalid username.
- Verifies command failure, expected error output, and no mutation of account databases.

**Important symbols / flow**
- `set -e`: fail-fast shell behavior.
- Shared harness imports:
  - `../../../common/config.sh` (environment/config snapshot helpers).
  - `../../../common/log.sh` (`log_start`, `log_status`).
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup on any exit path.
- Core check:
  - Pipes 3 entries to `chpasswd -e`:
    - `nobody:test`
    - `bar:bar2` (invalid user target for this test)
    - `lp:test2`
  - Captures stderr to `tmp/chpasswd.err`.
  - Uses `... && exit 1 || { status=$?; }` to force failure if command unexpectedly succeeds, otherwise record actual exit code.
- Assertions:
  - Exit status must be `1`.
  - stderr must match golden file `data/chpasswd.err` via `diff -au`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match baseline copies under `config/etc/*` via `compare_file.pl`.

**Dependencies**
- Runtime tools: `chpasswd`, `diff`, shell coreutils.
- Test harness scripts and baseline files in `../../../common/...` and `config/etc/...`.
- Expected stderr fixture: `data/chpasswd.err`.

**Integration role**
- Sits in `chpasswd-PAM` test suite as a negative-path case (“invalid user”) to enforce atomic/non-destructive behavior when mixed valid/invalid input is provided.

**Risks / fragility**
- Exact stderr matching can be brittle across distro/PAM/message wording changes.
- Assumes exit code `1` specifically (could vary with implementation changes).
- Relies on controlled test environment where modifying `/etc/*` is redirected/sandboxed by harness functions.

**Study notes**
- Pattern `cmd && exit 1 || { status=$?; }` is used to both invert expected failure and preserve original failure code under `set -e`.
- Final `trap '' 0` clears exit trap after explicit success cleanup.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/33_chpasswd-e_invalid_user/config.txt`

**Purpose**
- No content provided; likely a per-test config placeholder consumed by surrounding harness conventions.

**Important symbols / configuration**
- Empty file: no explicit overrides/settings defined here.

**Dependencies**
- Indirect only: whatever test harness expects from optional `config.txt`.

**Integration role**
- Indicates this case runs with default harness/test configuration.

**Risks / fragility**
- If harness semantics for empty config files change, behavior could shift subtly; currently implies “no-op”.

**Study notes**
- Absence of config reinforces that test logic is fully encoded in `chpasswd.test` + shared harness defaults.

