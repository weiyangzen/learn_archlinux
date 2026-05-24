# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/chgpasswd.test

Source group: `group-005671-a8fc4fde042f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/chgpasswd.test`

**Purpose**
- Regression test that `chgpasswd -h` prints the expected usage text and does not mutate account/group databases.

**Important symbols / configuration**
- `set -e`: hard-fail on command errors.
- Shared test harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Exit trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup + failure logging unless explicitly cleared.
- Golden output check:
  - `diff -au data/usage.out tmp/usage.out`
- File integrity checks after help invocation:
  - `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Runtime dependency on `chgpasswd` binary.
- Test data dependency on `data/usage.out`.
- Perl helper `../../../common/compare_file.pl`.
- Writable `tmp/` directory for `tmp/usage.out`.

**Integration role**
- Belongs to shadow `grouptools/chgpasswd` tests; validates CLI UX contract (`-h`) and side-effect safety for a read/help path.

**Risks / fragility**
- Usage output matching is exact; formatting/version/locale changes can fail test even if behavior is acceptable.
- Assumes deterministic environment and unchanged expected text file.
- Uses real `/etc/*` paths under test harness redirection; harness correctness is critical.

**Study notes**
- Test pattern is: setup sandboxed config -> run command -> compare output -> verify no DB mutations -> cleanup.
- Good reference for “help flag must be non-destructive” invariants in CLI tools.

---

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/config.txt`

**Purpose**
- Human-readable fixture description for account/group state used by this test directory.

**Important symbols / configuration**
- Comments indicate known plaintext passwords are intentionally not part of testsuite credentials.
- Documents `foo` user group/admin memberships across both `/etc/group` and `/etc/gshadow`, including asymmetric entries (“only in …”) to exercise edge layout cases.

**Dependencies**
- Indirect: consumed by surrounding test configuration machinery (`change_config`/fixture prep), not executed directly.

**Integration role**
- Serves as fixture intent documentation so expected account/group topology is explicit when validating non-modification behavior.

**Risks / fragility**
- Drift risk if actual fixture files under `config/etc/*` change without updating this description.
- Mixed membership/admin cases can confuse readers if not cross-checked with real fixture files.

**Study notes**
- Treat this as scenario metadata, not authoritative machine-checked state.
- The asymmetry notes (“only in /etc/group” vs “only in /etc/gshadow”) hint tests are designed around legacy/inconsistent group DB representations.

