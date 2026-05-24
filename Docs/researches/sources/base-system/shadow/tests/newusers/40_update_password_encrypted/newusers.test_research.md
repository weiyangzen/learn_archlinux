# Research: sources/base-system/shadow/tests/newusers/40_update_password_encrypted/newusers.test

Source group: `group-006745-3c7b9c50bf1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/40_update_password_encrypted/config.txt`

**Purpose**
- Declares test precondition: user `foo` must already exist, with known current password `fooPass`.

**Important Symbols / Configuration**
- Plain-language fixture statement only; no executable syntax.
- Encodes initial account state required before running `newusers.test`.

**Dependencies**
- Depends on surrounding test harness interpreting/using this fixture context.
- Implicitly tied to system account databases (`/etc/passwd`, `/etc/shadow`) prepared by common test setup.

**Integration Role**
- Serves as scenario metadata for test case `40_update_password_encrypted`.
- Aligns with the test goal: updating an existing user password using pre-encrypted input.

**Risks**
- If fixture setup is not enforced, test can produce false failures (e.g., missing `foo`) or false passes.
- Plain text statement can drift from actual fixture scripts/data if not kept synchronized.

**Study Notes**
- Confirm where `config.txt` is consumed in the shadow test framework and whether it is declarative-only or parsed.
- Cross-check user/password pre-state against `data/*` expected outputs and `data/newusers.list` input.


### `sources/base-system/shadow/tests/newusers/40_update_password_encrypted/newusers.test`

**Purpose**
- End-to-end regression test ensuring `newusers` can update an existing user’s password when input password is already encrypted.

**Important Symbols / Configuration**
- `set -e`: fail-fast on command errors.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup + failure logging on exit.
- Core command:
  - `newusers -c NONE data/newusers.list`
- Validation:
  - `../../common/compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Success path explicitly logs success, restores config, clears trap.

**Dependencies**
- Runtime tools: `sh`, `newusers`, Perl comparator script.
- Test data files: `data/newusers.list`, `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.
- Requires permissions/environment allowing controlled edits to `/etc/*` account databases (likely isolated test root/chroot via harness).

**Integration Role**
- Fits into shadow’s `newusers` test suite as a focused case for encrypted-password update semantics.
- Uses common harness conventions (logging, config save/restore, deterministic file comparison) for repository-wide consistency.

**Risks**
- High coupling to exact `/etc/*` file formatting/order; non-semantic formatting differences may fail test.
- Cleanup depends on trap and helper correctness; failed restore could contaminate subsequent tests.
- `-c NONE` behavior is critical but not explained inline; misunderstanding this option can hide intent.
- If environment is not isolated, touching real `/etc/*` would be unsafe.

**Study Notes**
- Inspect `data/newusers.list` to verify encrypted-password marker format and update target user.
- Review `config.sh` to understand what `change_config` modifies (possibly root/prefix paths or PAM settings).
- Verify comparator tolerance rules (whitespace/order sensitivity) to interpret failures correctly.

