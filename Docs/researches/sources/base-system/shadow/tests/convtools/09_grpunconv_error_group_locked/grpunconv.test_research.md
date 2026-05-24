# Research: sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/grpunconv.test

Source group: `group-005052-23239f8175cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/config.txt`

### Purpose
Defines the fixture scenario for this test case: a `group` entry (`foo`) has a password in `/etc/group` but no corresponding entry in `/etc/gshadow`. This sets up a conversion-sensitive state for `grpunconv`.

### Important symbols / configuration
- Text fixture: `group foo with a password, not in gshadow`
- Acts as human-readable case metadata; likely paired with generated files under `config/etc/*` by the test harness.

### Dependencies
- Consumed indirectly by shared test tooling in `tests/common` (exact parser/generator not shown in this snippet).
- Depends on the Shadow test framework convention that maps case config into `/etc/{group,gshadow,...}` test state.

### Integration role
- Provides the semantic precondition that `grpunconv` would operate on.
- Combined with `grpunconv.test`, it helps validate failure behavior when `/etc/group` is locked.

### Risks
- If the harness interpretation of this line changes, the fixture may no longer produce the intended passwd/group state.
- Ambiguity: this line alone does not show exact resulting file content; correctness relies on external tooling.

### Study notes
- Confirm how `config.txt` is transformed into `config/etc/*` in `tests/common`.
- Verify whether this case is specifically about lock handling or also about missing gshadow entries; current script asserts lock-error path.

---

## FILE: `sources/base-system/shadow/tests/convtools/09_grpunconv_error_group_locked/grpunconv.test`

### Purpose
End-to-end negative test ensuring `grpunconv` fails when `/etc/group` is locked, returns expected exit code, emits expected error text, and leaves account databases unchanged.

### Important symbols / configuration
- `set -e`: fail-fast shell behavior, with explicit capture around expected failing command.
- Sourced helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- Lifecycle functions:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Lock simulation:
  - `touch /etc/group.lock`
- Command under test:
  - `grpunconv 2>tmp/grpunconv.err && exit 1 || { status=$?; }`
- Assertions:
  - exit status must be `5`
  - stderr must match `data/grpunconv.err` via `diff -au`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match fixtures via `../../common/compare_file.pl`
- Cleanup trap:
  - On exit: log failure, restore config, remove lock file unless success path resets trap.

### Dependencies
- External binary: `grpunconv`
- Writable `/etc` test environment (creates `/etc/group.lock`, modifies system auth files in test context)
- Shared test framework scripts and Perl comparator
- Expected output fixture: `data/grpunconv.err`
- Temporary output path: `tmp/grpunconv.err`

### Integration role
- Part of Shadow `convtools` regression coverage for file-lock error handling.
- Verifies both functional contract (status code/message) and non-destructive behavior on failure.
- Guards against regressions that might ignore lock files or partially mutate auth databases.

### Risks
- Requires privileged or isolated environment; unsafe on real host without sandbox/chroot/container.
- `set -e` plus compound command style is subtle; future edits may break status-capture logic.
- Hardcoded expected status (`5`) may vary if upstream error-code conventions change.
- Exact stderr diff can be brittle across localization/message wording changes.

### Study notes
- This test encodes two invariants worth preserving:
  - lock detection returns a specific non-zero code;
  - failed conversion is atomic (no file mutations).
- Compare with sibling `grpunconv` lock/unlock tests to confirm consistency of exit codes and messages across error classes.

