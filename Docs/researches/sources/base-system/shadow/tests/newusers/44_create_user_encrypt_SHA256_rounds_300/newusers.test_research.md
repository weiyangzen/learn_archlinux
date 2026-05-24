# Research: sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300/newusers.test

Source group: `group-006769-d09e2900178d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300/config.txt`

### Purpose
Empty per-test config override file. It indicates this test relies on default shared test harness configuration.

### Important symbols/configuration
- No local variables or directives defined.

### Dependencies
- Indirectly depends on harness behavior in `../../common/config.sh` that may read this file pattern.

### Integration role
- Serves as a placeholder in the test directory structure; keeps test layout consistent with other cases that may require config overrides.

### Risks
- Easy to assume test-specific config exists when it does not.
- If harness semantics change to require explicit entries, this file may silently become insufficient.

### Study notes
- Verify in harness docs/scripts whether empty `config.txt` has semantic meaning vs. being ignored.


## FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300/newusers.test`

### Purpose
Regression/behavior test for `newusers` password hashing rounds: when invoked with SHA256 and `-s 300`, effective rounds must clamp to SHA256 minimum (`1000`).

### Important symbols/configuration
- `set -e`: fail fast on command errors.
- Sources harness scripts:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core command under test:
  - `newusers -c SHA256 -s 300 data/newusers.list`
- Validation:
  - File comparisons via `../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`
  - Round extraction:
    - `sed -n 's/^foo:\$5\$rounds=\([0-9]*\)\$.*$/\1/p' /etc/shadow`
  - Expected rounds: `1000`

### Dependencies
- System tools: `newusers`, `sed`, `grep`, POSIX shell.
- Perl comparator script: `../../common/compare_file.pl`.
- Test fixtures under `data/` (`newusers.list`, expected passwd/group/shadow/gshadow files).
- Requires privilege/context allowing writes to `/etc/*` in test environment (likely isolated chroot/container).

### Integration role
- Part of shadow’s `newusers` test matrix covering encryption algorithm + rounds edge cases.
- Confirms policy enforcement (minimum rounds) rather than raw argument passthrough.
- Protects against regressions in crypt option parsing and defaults/clamping logic.

### Risks
- Brittle parsing: assumes shadow entry format includes explicit `rounds=` and user `foo`.
- Environment-sensitive: touching real `/etc/*` is dangerous outside controlled test sandbox.
- Potential false negatives if upstream defaults change format while semantics remain correct.
- Trap on `EXIT` (`0`) is broad; script correctly clears trap at end, but premature shell behavior changes could impact cleanup.

### Study notes
- `$5$` in shadow denotes SHA256; this test specifically checks SHA256 minimum rounds behavior.
- Cross-check sibling tests (likely SHA512/min-max variants) to map full rounding/clamping policy.
- If modern crypt defaults evolve, update expected fixtures and parsing logic together.

