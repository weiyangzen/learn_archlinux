# Research: sources/base-system/shadow/tests/usertools/useradd/51_useradd_already_exist/useradd.test

Source group: `group-007897-863b62d1e608`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — scenario fixture description

**Purpose**
- Defines the pre-test account/group state for a duplicate-user check in `useradd` tests.
- Documents that user `foo` already exists across mixed group metadata locations.

**Important symbols/configuration**
- Credential comments indicate known test passwords for `root` and `myuser` (and “no testsuite password” note).
- Group-state matrix for `foo`:
  - member of `users` only in `/etc/group`
  - member of `tty` only in `/etc/gshadow`
  - member of `floppy`
  - admin of `disk`
  - admin+member of `fax`
  - admin+member of `cdrom` only in `/etc/gshadow`
- This intentionally creates inconsistent/edge-case split between `/etc/group` and `/etc/gshadow`.

**Dependencies**
- Consumed indirectly by test harness config staging (`change_config`/`save_config` workflow in companion test script).
- Relies on shadow test framework conventions for generating `config/etc/*` files.

**Integration role**
- Serves as human-readable fixture intent for the test case `51_useradd_already_exist`.
- Ensures duplicate-user detection is validated even when group database state is non-trivial.

**Risks**
- If fixture generation drifts from this description, test intent can silently diverge.
- Plaintext password hints in comments are acceptable for tests but risky if copied into non-test contexts.

**Study notes**
- The key learning target is not group semantics themselves, but proving `useradd foo` fails before mutating any account DB, regardless of complex existing memberships/admin flags.

---

## `useradd.test` — duplicate user rejection test

**Purpose**
- Verifies `useradd` rejects creating an already-existing user (`foo`), returns exit code `9`, emits expected error output, and leaves account files unchanged.

**Important symbols/configuration**
- `set -e`: fail-fast behavior for command errors.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: guaranteed cleanup + failure logging on exit unless cleared.
- Sourced helpers:
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Core assertions:
  - `useradd foo` must fail; captured stderr to `tmp/usage.out`.
  - `status` must equal `"9"`.
  - `tmp/usage.out` must match golden file `data/usage.out` via `diff -au`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match corresponding `config/etc/*` snapshots via `compare_file.pl`.

**Dependencies**
- Shadow test framework shell helpers and Perl comparator.
- Presence of fixture files under `config/etc/*` and expected stderr at `data/usage.out`.
- Functional `useradd` binary in test environment.

**Integration role**
- Regression guard for `useradd` duplicate-account path.
- Confirms both API behavior (exit code/message) and transactional safety (no DB mutation).

**Risks**
- Exact stderr diff is brittle across localization/version message wording changes.
- Hardcoded exit code (`9`) may break if upstream status mapping changes.
- `set -e` with compound command patterns can obscure root cause when failures happen mid-pipeline.
- Writes to real `/etc/*` in test context assume isolation/sandboxed environment.

**Study notes**
- This is a strong “behavior + side-effect” test pattern: validate error contract and immutability.
- The pre/post file comparisons are the most critical safety check for system account tools.

