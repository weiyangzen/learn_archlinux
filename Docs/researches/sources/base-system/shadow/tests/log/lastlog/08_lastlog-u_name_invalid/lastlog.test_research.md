# Research: sources/base-system/shadow/tests/log/lastlog/08_lastlog-u_name_invalid/lastlog.test

Source group: `group-006541-0dce491408a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/lastlog/08_lastlog-u_name_invalid/config.txt`

### Purpose
Defines precondition data for the test scenario: a known valid account (`foo`, UID 1000) exists before running `lastlog -u me`.

### Important symbols / configuration
- `user foo exists, UID 1000`: declarative fixture input consumed by the shadow test harness.

### Dependencies
- Depends on the surrounding test framework’s config parser (likely from shared `common` scripts) to materialize or validate user state.

### Integration role
- Anchors the environment so the invalid username case is meaningful (ensures system has at least one normal user while querying a non-existent `me`).

### Risks
- If fixture application is skipped or inconsistent across environments, failure mode may become ambiguous (test could fail for unrelated passwd/user DB issues).

### Study notes
- This file is intentionally minimal; behavior is driven by harness semantics, not shell logic here.
- Confirm in framework docs how `config.txt` directives are interpreted (create user vs assert user exists).

---

## FILE: `sources/base-system/shadow/tests/log/lastlog/08_lastlog-u_name_invalid/lastlog.test`

### Purpose
Verifies `lastlog -u <invalid-name>` error handling:
- command must fail,
- exit status must be `1`,
- stderr must match expected usage/error text (`data/lastlog.err`).

### Important symbols / configuration
- `set -e`: abort on unhandled command failure.
- `log_start`, `log_status`: standardized test reporting hooks.
- `save_config` / `restore_config` / `change_config`: shared environment lifecycle helpers.
- `trap '... restore_config' 0`: cleanup and failure status on script exit.
- `> /var/log/lastlog`: truncates/recreates file explicitly for controlled test state.
- `lastlog -u me 2>tmp/lastlog.err && exit 1 || { status=$?; }`: captures expected non-zero status without breaking `set -e`.
- `diff -au data/lastlog.err tmp/lastlog.err`: golden-output assertion.

### Dependencies
- Shell includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- External tools/binaries:
  - `lastlog`, `diff`, `cat`, `test`, `rm`
- Filesystem/runtime assumptions:
  - writable `/var/log/lastlog`
  - writable local `tmp/` directory
  - expected file `data/lastlog.err`

### Integration role
- Part of shadow’s regression suite for `lastlog` CLI validation.
- Confirms consistent UX/contract for invalid username handling, including exact stderr text.

### Risks
- Global side effect: directly truncates `/var/log/lastlog` and comment notes it “will not be restored”; unsafe outside isolated test environments.
- Brittle output matching: exact `diff` can fail on minor wording/localization changes.
- Requires privileges permitting writes to `/var/log`; may fail under restricted CI/container setups.
- Uses hardcoded invalid user `me`; if such user exists in a test image, expected behavior changes.

### Study notes
- The `&& exit 1 || { status=$?; }` pattern is deliberate: it enforces failure expectation under `set -e`.
- Trap is cleared (`trap '' 0`) only after explicit success path and restore.
- Good candidate to review alongside sibling `lastlog` tests for shared status-code conventions and localization handling.

