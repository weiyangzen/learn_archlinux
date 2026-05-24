# Research: sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/useradd.test

Source group: `group-007741-f4dc71185ee7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/config.txt`

**Purpose**
- Defines the synthetic account/group state used by this `useradd` negative-usage test case.
- Documents expected baseline identities so post-test file comparisons can verify **no mutation** occurred.

**Important symbols / configuration**
- Commented credential hints:
  - root password marker: `rootF00barbaz`
  - myuser password marker: `myuserF00barbaz`
- User/group topology for `foo` is intentionally irregular:
  - Membership/admin entries split across `/etc/group` and `/etc/gshadow`
  - Some memberships appear in only one file (e.g., `users` only in group, `tty` only in gshadow)
- This asymmetry increases sensitivity when verifying file integrity after failed `useradd`.

**Dependencies**
- Consumed indirectly by test harness setup (`save_config`, `change_config`, `restore_config`) in shared test infra.
- Paired with `config/etc/{passwd,group,shadow,gshadow}` snapshot files used later by `compare_file.pl`.

**Integration role**
- Serves as a fixture descriptor for the case directory `12_useradd_usage-d_invalid3`.
- Supports invariant: invalid CLI usage must not alter identity databases.

**Risks**
- If fixture comments drift from actual snapshot files, debugging becomes misleading.
- Split group/gshadow memberships are edge-case heavy; fragile if upstream tools normalize files differently.

**Study notes**
- The fixture is crafted to catch subtle cross-file side effects, not just obvious account additions.

---

### `sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/useradd.test`

**Purpose**
- Verifies `useradd` behavior on invalid `-d` input (`home/nobody` without leading `/`).
- Asserts both:
  1. Correct failure code (`3`)
  2. Correct usage/error output
  3. No changes to `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Important symbols / configuration**
- `set -e`: abort on unexpected command failures.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: fail-safe cleanup and status logging on exit.
- Shared harness includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Core invocation:
  - `useradd -d 'home/nobody' nobody 2>tmp/usage.out && exit 1 || { status=$?; }`
  - Captures expected nonzero exit and preserves code in `status`.
- Assertions:
  - `test "$status" = "3"`
  - `diff -au data/usage.out tmp/usage.out`
  - `compare_file.pl ...` for four account DB files.
- Success path ends with `log_status ... "SUCCESS"`, `restore_config`, `trap '' 0`.

**Dependencies**
- System binary: `useradd`.
- Test data: `data/usage.out` expected stderr.
- Utility scripts: `compare_file.pl`, plus config/log helpers.
- Writable temp path: `tmp/usage.out`.

**Integration role**
- One targeted negative test in shadow’s usertools suite, guarding CLI validation contract and side-effect-free failure semantics.
- Helps prevent regressions where invalid args still touch account DB files.

**Risks**
- Exit code expectation (`3`) is implementation-specific; may break if upstream changes error-code mapping.
- Usage text diff is strict; minor wording/format changes can fail test without semantic regression.
- Relies on environment being correctly staged by shared config helpers.

**Study notes**
- Pattern worth reusing: assert failure code + message + filesystem invariants.
- The trap strategy ensures restoration even under early exits, reducing flaky cross-test contamination.

