# Research: sources/base-system/shadow/tests/grouptools/gpasswd/44_gpasswd_-r_locked_gshadow/gpasswd.test

Source group: `group-005910-07921735a70c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/44_gpasswd_-r_locked_gshadow/config.txt`

**Purpose**
- Defines the account/group fixture state used by this test case, especially split membership/admin data across `/etc/group` vs `/etc/gshadow`.

**Important symbols / configuration**
- Password hints in comments:
  - root: `rootF00barbaz`
  - myuser: `myuserF00barbaz`
- Group-state declarations for `foo`:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` normal membership
  - `disk` admin-only
  - `fax` admin + member
  - `cdrom` admin + member, only in `/etc/gshadow`

**Dependencies**
- Consumed by the shared test harness (`change_config` / saved config templates) to materialize `config/etc/*` baseline files.

**Integration role**
- Provides a mixed/edge-case group topology so `gpasswd` behavior is validated against both synchronized and desynchronized group/gshadow entries.

**Risks**
- Drift between these textual declarations and actual `config/etc/group` + `config/etc/gshadow` fixtures could cause misleading failures.
- “only in …” cases are fragile if fixture generation normalizes entries unexpectedly.

**Study notes**
- This fixture is intentionally asymmetric; that is likely key for regression coverage around gshadow locking and update paths.


## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/44_gpasswd_-r_locked_gshadow/gpasswd.test`

**Purpose**
- Verifies `gpasswd -r users` fails when `/etc/gshadow` is locked, and confirms no account database files are modified.

**Important symbols / configuration**
- `set -e`: fail-fast script behavior.
- Harness includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config` then `change_config`
  - `trap ... restore_config; rm -f /etc/gshadow.lock` on exit/failure
- Core test actions:
  - `touch /etc/gshadow.lock`
  - run `gpasswd -r users`, capture nonzero `status` (expects `1`)
  - compare stderr with golden file: `diff -au data/gpasswd.err tmp/gpasswd.err`
- Integrity checks:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`

**Dependencies**
- External commands: `gpasswd`, `diff`, `touch`, `cat`, `test`, `rm`.
- Test infra: `log_start`, `log_status`, `save_config`, `restore_config`, `change_config`, `compare_file.pl`.
- Fixture files under `config/etc/*` and expected stderr under `data/gpasswd.err`.

**Integration role**
- Negative-path lock-handling test in the `grouptools/gpasswd` suite.
- Guards behavior contract: lock detection must return failure status and preserve all auth/group files.

**Risks**
- Hardcoded status `1` may be implementation-dependent across platforms/versions.
- Requires permission to create `/etc/gshadow.lock`; environment constraints can produce false negatives.
- Exact stderr diff is brittle to localization or wording changes.

**Study notes**
- The test asserts both error signaling and non-mutation, which is stronger than status-only checks.
- Lock file is explicitly removed before final file comparisons, avoiding cleanup-induced noise.

