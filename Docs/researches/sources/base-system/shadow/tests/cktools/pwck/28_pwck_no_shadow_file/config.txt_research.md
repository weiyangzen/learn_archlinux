# Research: sources/base-system/shadow/tests/cktools/pwck/28_pwck_no_shadow_file/config.txt

Source group: `group-005013-6574c1345bc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/28_pwck_no_shadow_file/config.txt`

**Purpose**
- Test dataset description for a `pwck` scenario where `/etc/shadow` is missing.
- Documents expected user/group relationships used by the fixture.

**Important symbols / configuration**
- Commented credential notes:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Group-membership expectations for `foo`, including split state between `/etc/group` and `/etc/gshadow`:
  - Member only in `/etc/group`: `users`
  - Member only in `/etc/gshadow`: `tty`
  - Normal membership: `floppy`
  - Admin-only: `disk`
  - Admin+member: `fax`
  - Admin+member only in `/etc/gshadow`: `cdrom`

**Dependencies**
- Consumed indirectly by test harness config setup (`save_config`/`change_config` in test script), not executed itself.

**Integration role**
- Serves as human-readable fixture intent so expected `pwck` diagnostics can be validated against a known inconsistent account/group state.

**Risks**
- Comments can drift from actual generated fixture files (`config/etc/*`), causing confusing failures.
- Contains plaintext test passwords (acceptable for test fixtures, but still sensitive pattern).

**Study notes**
- Useful for understanding why `pwck` output should include cross-file consistency issues beyond just missing `/etc/shadow`.


### FILE: `sources/base-system/shadow/tests/cktools/pwck/28_pwck_no_shadow_file/pwck.test`

**Purpose**
- End-to-end regression test verifying `pwck -r` behavior when `/etc/shadow` does not exist.
- Confirms both exit status and exact diagnostic output, plus no unintended file modifications.

**Important symbols / configuration**
- `set -e`: fail-fast on unexpected command errors.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '... FAILURE ... restore_config' 0` for cleanup on any exit path
- Core assertions:
  - Remove `/etc/shadow` via `rm -f /etc/shadow`
  - Run `pwck -r >tmp/pwck.out` expecting failure; captures `$status`
  - `test "$status" = "2"` enforces expected return code
  - `diff -au data/pwck.out tmp/pwck.out` enforces exact report text
  - File integrity checks with `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/gshadow`
  - Verifies `/etc/shadow` remains absent (`test ! -f /etc/shadow`)

**Dependencies**
- External binaries/tools: `pwck`, `diff`, `rm`, `cat`, POSIX shell.
- Project utilities: logging/config scripts and `compare_file.pl`.
- Fixture artifacts: `data/pwck.out`, `config/etc/*`.

**Integration role**
- Part of `shadow` cktools `pwck` suite; protects behavior contract for missing-shadow edge case and output stability.

**Risks**
- Output diff is brittle: localized/system-version wording changes in `pwck` can fail test.
- Requires permissions and environment allowing writes/removal under `/etc` (likely isolated test root); unsafe outside harnessed test env.
- `set -e` + expected-failure pattern is carefully written; small edits could break status capture logic.

**Study notes**
- Good example of “expected command failure” handling under `set -e`:
  - `cmd && exit 1 || { status=$?; }`
- Demonstrates strong regression style: validate status, stdout/stderr content proxy, and post-state of system files.

