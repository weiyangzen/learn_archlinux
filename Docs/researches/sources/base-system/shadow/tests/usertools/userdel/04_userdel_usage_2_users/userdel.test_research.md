# Research: sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/userdel.test

Source group: `group-007989-ea1688d77acc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/config.txt`

**Purpose**
Defines the test fixture scenario for a `userdel` misuse case (passing two usernames), including expected account/group topology before the command runs.

**Important symbols / configuration**
- Commented credential hints:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- Group membership/admin matrix for `foo`, including intentional split-state cases:
  - Present only in `/etc/group` for `users`
  - Present only in `/etc/gshadow` for `tty`
  - Member/admin combinations for `floppy`, `disk`, `fax`, `cdrom`
  - `cdrom` admin/member only in `/etc/gshadow`

**Dependencies**
- Consumed by the test harness setup (`change_config` + fixture files under `config/etc/*`), not executable by itself.
- Relies on shadow test infrastructure interpreting these human-readable fixture notes consistently with actual fixture files.

**Integration role**
Acts as documentation and validation intent for the matching fixture state used by `userdel.test`, especially to ensure no unintended account/group mutation occurs on argument error.

**Risks**
- Drift risk: comments can diverge from actual `config/etc/{group,gshadow,...}` fixture content.
- Asymmetric `/etc/group` vs `/etc/gshadow` entries are deliberate but fragile; future maintainers may “normalize” them and invalidate edge-case coverage.

**Study notes**
- This file encodes why the fixture is complex: it stresses behavior when group databases are inconsistent, while command invocation should still fail early with usage status.

---

## `sources/base-system/shadow/tests/usertools/userdel/04_userdel_usage_2_users/userdel.test`

**Purpose**
Verifies `userdel` behavior for incorrect invocation with multiple usernames (`userdel -f bin nobody`): must fail with exit code `2`, print expected usage text, and leave account databases unchanged.

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion flow:
  - Run command, capture nonzero status.
  - Assert `status == 2`.
  - `diff -au data/usage.out tmp/usage.out` for exact usage output.
  - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture via `compare_file.pl`.

**Dependencies**
- External command under test: `userdel`.
- Test data: `data/usage.out`, `config/etc/*`.
- Shared utilities: `config.sh`, `log.sh`, `compare_file.pl`.
- Writable `tmp/` directory for captured stderr.

**Integration role**
This is a negative CLI-contract test in the shadow usertools suite: enforces stable diagnostics + non-mutating behavior on invalid argument count.

**Risks**
- Brittle output assertion: exact `diff` against usage text may fail on harmless upstream formatting/localization changes.
- Assumes exit code `2` is stable API behavior.
- Uses real `/etc/*` paths under harness control; misconfigured harness could affect host state if isolation is broken.

**Study notes**
- Test intentionally checks both UX contract (usage text/status) and safety contract (no file mutation).
- The complex fixture from `config.txt` broadens confidence that early argument validation prevents partial side effects even with irregular group metadata.

