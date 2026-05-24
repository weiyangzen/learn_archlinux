# Research: sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/usermod.test

Source group: `group-007122-adc7087f562b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/config.txt`

### Purpose
Defines the initial account/group fixture for this test case: user `foo` appears in mixed membership/admin states across `/etc/group` and `/etc/gshadow`, including intentional asymmetries (“only in …”).

### Important Symbols / Configuration
- Fixture statements:
  - `user foo` in `users` only via `/etc/group`
  - `user foo` in `tty` only via `/etc/gshadow`
  - `user foo` member of `floppy`
  - `user foo` admin of `disk`
  - `user foo` admin+member of `fax`
  - `user foo` admin+member of `cdrom` only via `/etc/gshadow`
- This is a text-driven setup input, not executable logic.

### Dependencies
- Consumed by the shared test harness (`change_config` path in the shell test) to materialize `config/etc/*` and live `/etc/*` test state.

### Integration Role
- Provides a nontrivial identity/group baseline so `usermod -v` failure handling can be validated against potentially sensitive account metadata.
- Supports “no side effects on failure” checks in the companion script.

### Risks
- Cross-file group asymmetry is intentional; if harness normalization behavior changes, expected comparisons may fail.
- Ambiguity for newcomers: “only in …” semantics depend on harness implementation not shown here.

### Study Notes
- Treat this as fixture DSL for shadow tests.
- Useful for understanding how shadow test suite models `/etc/group` vs `/etc/gshadow` divergence.


## FILE: `sources/base-system/shadow/tests/subids/37_usermod_-v_invalid_range/usermod.test`

### Purpose
Verifies `usermod` rejects an invalid subordinate-ID range (`min > max`) for `-v` and exits with the expected failure code, without mutating account databases.

### Important Symbols / Configuration
- `set -e`: hard-fail on unexpected command errors.
- Sources shared helpers:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Core assertion path:
  - Runs `usermod -v 110000-100000 foo`
  - Expects command failure and captures `$status`
  - Requires `status == 3`
- Output validation:
  - Compares stderr against `data/usermod.err` via `diff -au`
- State-integrity checks (must remain unchanged):
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`
  - via `../../common/compare_file.pl` against `config/etc/*`

### Dependencies
- External command: `usermod`.
- Shared test harness scripts in `../../common/`.
- Expected error artifact: `data/usermod.err`.
- Perl comparator utility: `compare_file.pl`.
- Writable temp path: `tmp/usermod.err`.

### Integration Role
- Negative-path coverage for subid parsing in the shadow test suite.
- Guards both user-visible behavior (error message + exit code) and transactional safety (no partial writes to identity/subid files).

### Risks
- Exit code `3` is hardcoded; upstream behavior changes could break test even if failure remains correct.
- Exact stderr diff is brittle to wording/localization changes.
- Relies on environment/harness consistency for `/etc/*` snapshot restore.

### Study Notes
- Good example of shadow tests combining:
  - semantic failure checks,
  - precise diagnostics checks,
  - and post-failure filesystem invariants.
- The `&& exit 1 || { status=$?; }` pattern is deliberate to ensure failure is mandatory and status is captured.

