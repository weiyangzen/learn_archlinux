# Research: sources/base-system/shadow/tests/convtools/17_pwunconv_no_shadow_file/pwunconv.test

Source group: `group-005076-f3b2531a4997`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/17_pwunconv_no_shadow_file/config.txt`

**Purpose**
- Human-readable test scenario notes for `pwunconv` behavior when `/etc/shadow` is absent.
- Documents intended account/group setup and password fixtures used by the test config files.

**Important symbols / configuration**
- Comments indicate expected password material:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Scenario constraints:
  - `user foo` belongs to `users`.
  - `group bar` is tracked in `gshadow`, not `group` (split-group metadata expectation).

**Dependencies**
- Indirectly depends on companion `config/etc/*` fixture files (not shown here) that encode the actual system-file content.
- Consumed by humans and test maintainers; not parsed by the shell test directly.

**Integration role**
- Acts as scenario documentation for this numbered convtools test case (`17_*`), helping explain why post-`pwunconv` file comparisons should look a specific way.

**Risks**
- Drift risk: comments can become stale relative to actual fixture files.
- Ambiguity risk: wording like “is gshadow, not group” may be misread without seeing `config/etc/group` and `config/etc/gshadow`.

**Study notes**
- Treat this file as intent/context only; source of truth for assertions is in `compare_file.pl` checks against fixture files.

---

### `sources/base-system/shadow/tests/convtools/17_pwunconv_no_shadow_file/pwunconv.test`

**Purpose**
- Regression test ensuring `pwunconv` exits successfully and preserves expected account/group state when `/etc/shadow` does not exist.

**Important symbols / configuration**
- `set -e`: fail fast on command errors.
- Shared harness imports:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on exit/failure.
- Core action:
  - `rm -f /etc/shadow`
  - `pwunconv`
- Assertions:
  - compare `/etc/passwd`, `/etc/group`, `/etc/gshadow` with fixture files via `../../common/compare_file.pl`
  - assert `/etc/shadow` is absent via `test ! -f /etc/shadow`

**Dependencies**
- Runtime tools: `pwunconv`, POSIX shell utilities (`rm`, `test`), Perl comparator script.
- Test harness functions from `common` scripts.
- Fixture files under local `config/etc/`.

**Integration role**
- One case in `shadow` convtools tests validating edge behavior (missing shadow file) in password database conversion tooling.
- Verifies both command success and filesystem end-state invariants.

**Risks**
- High environment coupling: manipulates real `/etc/*` paths, so it assumes isolated/chroot test environment.
- Cleanup robustness relies on `restore_config` correctness; failures there can contaminate subsequent tests.
- `set -e` can hide intermediate diagnostics if a step fails before explicit logging.

**Study notes**
- This test checks idempotent/safe behavior for an absent-shadow condition, not full passwd/shadow merge logic.
- Success criteria are state-based (file content and file existence), not just exit code.

