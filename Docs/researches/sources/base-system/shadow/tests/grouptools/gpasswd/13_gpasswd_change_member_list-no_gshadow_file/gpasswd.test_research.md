# Research: sources/base-system/shadow/tests/grouptools/gpasswd/13_gpasswd_change_member_list-no_gshadow_file/gpasswd.test

Source group: `group-005794-e36ca1450f87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/13_gpasswd_change_member_list-no_gshadow_file/config.txt`

### Purpose
Defines the initial test fixture context for a `gpasswd` member-list mutation scenario when `/etc/gshadow` is absent.

### Important symbols / configuration
- Commented credentials:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Fixture statement: `user foo, in group users`

### Dependencies
- Consumed indirectly by the test harness/config loader (`change_config` flow in shared test infra).
- Assumes fixture tooling can materialize this state into `/etc/{passwd,group,shadow}`.

### Integration role
- Serves as the human-readable setup contract for this case: start with one member (`foo`) in `users`, then test transition to zero members.

### Risks
- If fixture parsing rules differ from this plain-text description, test intent and actual setup may diverge.
- Password comments are documentation-only here; misuse could cause false assumptions about authentication steps.

### Study notes
- Confirm how `config.txt` is interpreted by common setup scripts versus files under `config/` and `data/`.
- Verify whether “user foo, in group users” is authoritative or supplemental to generated fixture files.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/13_gpasswd_change_member_list-no_gshadow_file/gpasswd.test`

### Purpose
Validates that `gpasswd -M "" users` correctly clears group members when `/etc/gshadow` does not exist, without unintended changes to passwd/shadow and without recreating gshadow.

### Important symbols / configuration
- `set -e`: fail fast on command errors.
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure
  - `change_config` to apply test fixture
- Core actions:
  - `rm -f /etc/gshadow`
  - `gpasswd -M "" users`
- Assertions via `compare_file.pl`:
  - `/etc/passwd` equals `config/etc/passwd`
  - `/etc/group` equals `data/group`
  - `/etc/shadow` equals `config/etc/shadow`
  - `test ! -f /etc/gshadow`

### Dependencies
- External binaries/scripts: `gpasswd`, `compare_file.pl`, POSIX shell tools.
- Privileged writes to `/etc/*`.
- Correct behavior of shared test utilities (`save_config`, `change_config`, `restore_config`, logging).

### Integration role
- Regression test in shadow’s grouptools suite for a specific edge condition: member-list update with missing `gshadow`.
- Ensures compatibility behavior and file integrity boundaries across account databases.

### Risks
- Direct mutation of host `/etc` is high-impact if run outside isolated test environment.
- Test assumes deterministic file ordering/content in `/etc/group`.
- Uses `echo -n`, which can vary across shells (minor portability concern).

### Study notes
- Inspect `data/group` expected output to confirm exact member-removal semantics.
- Review `change_config` implementation to understand how fixture files are staged and restored.
- Compare neighboring `gpasswd` tests to map behavior differences with/without `/etc/gshadow`.

