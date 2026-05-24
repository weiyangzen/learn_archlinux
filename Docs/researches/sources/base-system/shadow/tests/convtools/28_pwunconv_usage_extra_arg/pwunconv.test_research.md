# Research: sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/pwunconv.test

Source group: `group-005108-65f64014e3e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/config.txt`

### Purpose
Defines the test fixture state/comments for a `pwunconv` negative-usage test. It documents intended account/group topology used by `change_config` setup.

### Important symbols / configuration
- Commented password hints:
  - root: `rootF00barbaz`
  - myuser: `myuserF00barbaz`
- Group membership/admin edge cases for user `foo`:
  - Present in `users` only via `/etc/group`
  - Present in `tty` only via `/etc/gshadow`
  - Normal member of `floppy`
  - Admin-only of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only via `/etc/gshadow`

### Dependencies
- Consumed indirectly by the shared test harness (`change_config`, fixture copy logic in `../../common/config.sh`).
- Relies on companion fixture files under `config/etc/*` for actual assertions.

### Integration role
Provides a deliberately irregular group/shadow mapping baseline so the test can prove `pwunconv` argument validation does not mutate any account database files.

### Risks
- This text is descriptive, not executable; drift can occur if fixture files change but comments are not updated.
- “Only in /etc/group” / “only in /etc/gshadow” conditions are sensitive and can break expectations if normalization scripts run.

### Study notes
- Treat this file as scenario documentation; authoritative expected state is in `config/etc/{passwd,group,shadow,gshadow}`.
- The edge cases here are useful for understanding shadow-suite behavior around inconsistent group metadata.

---

## FILE: `sources/base-system/shadow/tests/convtools/28_pwunconv_usage_extra_arg/pwunconv.test`

### Purpose
Shell test ensuring `pwunconv`:
1. Fails with status `2` when called with an extra argument.
2. Prints the expected usage text.
3. Leaves `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged.

### Important symbols / configuration
- `set -e`: aborts on unhandled errors.
- Harness imports:
  - `../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../common/log.sh` (`log_start`, `log_status`)
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core check:
  - `pwunconv foo 2>tmp/usage.out && exit 1 || status=$?`
  - Asserts `status == 2`
- Output validation:
  - `diff -au data/usage.out tmp/usage.out`
- No-side-effect validation:
  - `../../common/compare_file.pl` against all four account DB files.

### Dependencies
- Runtime command: `pwunconv`
- Shell utilities: `diff`, `cat`, `test`, `rm`
- Project helpers: `config.sh`, `log.sh`, `compare_file.pl`
- Fixture/expected files:
  - `data/usage.out`
  - `config/etc/passwd`, `group`, `shadow`, `gshadow`

### Integration role
Part of shadow’s `convtools` regression coverage, specifically CLI misuse handling. It guards contract-level behavior (exit code + usage text + filesystem immutability) for invalid invocation paths.

### Risks
- Exact usage-text diff is brittle to benign wording/format changes (localization, punctuation, version updates).
- Exit code expectation (`2`) is implementation-specific; upstream behavior changes can break test without functional regression.
- Writes to `tmp/usage.out`; requires writable test directory and stable cleanup.

### Study notes
- The `&& exit 1 || ...` idiom intentionally inverts success to enforce failure-path testing while preserving captured status.
- Strong cleanup discipline: both trap-based restoration and explicit success-path `restore_config` + `trap '' 0`.
- This is a negative-path integrity test: argument validation must happen before any account DB transformation logic.

