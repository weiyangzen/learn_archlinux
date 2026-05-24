# Research: sources/base-system/shadow/tests/newusers/36_create_user_encrypted/newusers.test

Source group: `group-006729-a470e9657a41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/36_create_user_encrypted/config.txt`
### Purpose
- No content is provided in this file chunk, so no test-local configuration can be inferred.

### Important symbols/configuration
- None visible.

### Dependencies
- Unknown from this file alone.

### Integration role
- Likely a placeholder or optional per-test config file used by shared test helpers, but this is not confirmable from the empty content.

### Risks
- Empty config can be intentional, but if the harness expects values here, behavior may silently rely on defaults.

### Study notes
- Verify whether `../../common/config.sh` reads this file implicitly and whether empty means “default settings”.

---

## `sources/base-system/shadow/tests/newusers/36_create_user_encrypted/newusers.test`
### Purpose
- End-to-end shell test validating that `newusers` can create a user when the password in input is already encrypted.

### Important symbols/configuration
- `set -e`: fail fast on any command error.
- `log_start`, `log_status`: lifecycle logging from shared test utilities.
- `save_config` / `restore_config` / `change_config`: test environment setup/teardown hooks.
- `trap '...; restore_config' 0`: ensures cleanup and failure logging on exit unless explicitly cleared.
- `newusers -c NONE data/newusers.list`: core action under test; `-c NONE` disables crypt method processing so pre-encrypted password input is used as-is.
- File assertions via `../../common/compare_file.pl` against:
  - `/etc/passwd`
  - `/etc/group`
  - `/etc/shadow`
  - `/etc/gshadow`

### Dependencies
- Shared scripts: `../../common/config.sh`, `../../common/log.sh`
- Perl comparator: `../../common/compare_file.pl`
- Input/expected fixtures under local `data/` directory.
- System tool under test: `newusers`
- Writable system account DB files in test environment.

### Integration role
- Part of the shadow suite’s `newusers` regression coverage; verifies coordinated updates across passwd/group/shadow/gshadow for encrypted-password user creation.

### Risks
- High coupling to exact file contents/order; fragile if defaults or formatting differ across environments.
- Test touches global account files (`/etc/*`), so isolation/sandboxing is critical.
- `trap` initially marks failure on any exit path; success path must always clear trap (`trap '' 0`) to avoid false failure logging.

### Study notes
- Confirm what `change_config` modifies (likely temp paths/chroot/test root) to ensure this is safe and non-host-mutating.
- Inspect `data/newusers.list` and expected `data/{passwd,group,shadow,gshadow}` for exact semantics of “already encrypted password”.
- Check whether `compare_file.pl` ignores irrelevant differences (timestamps/order/permissions) or requires byte-identical content.

