# Research: sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/gpasswd.test

Source group: `group-005241-350e4a38a956`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/config.txt`

### Purpose
Defines minimal test fixture data for the failure scenario: a single group entry (`foo`, GID `1000`) used by the `gpasswd` test.

### Important Symbols / Configuration
- `group foo, GID 1000`: expected group target for `gpasswd -A root foo`.

### Dependencies
- Consumed by shared test harness logic (`save_config` / `change_config`) from common shell includes.
- Indirectly depends on how fixture generation maps this text into `/etc/group` and related files.

### Integration Role
Acts as deterministic input state so the failure test can focus on `gshadow` open failure behavior rather than group existence issues.

### Risks
- If fixture parsing semantics change, this minimal line may no longer produce expected `/etc/group` state.
- No explicit users/admin members in fixture could hide interactions with richer group metadata.

### Study Notes
- Confirm how this DSL line is transformed into concrete files in `config/etc/*`.
- Verify whether default gshadow entries are auto-generated for `foo` or supplied elsewhere.

---

## FILE: `sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/gpasswd.test`

### Purpose
Negative test ensuring `gpasswd -A root foo` fails cleanly when `/etc/gshadow` cannot be opened for read/write.

### Important Symbols / Configuration
- `set -e`: abort on unhandled command failures.
- Common includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle hooks:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/gshadow`
- Assertions:
  - Exit status must equal `1`.
  - `tmp/gpasswd.err` must match `data/gpasswd.err` via `diff -au`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must remain identical to fixture (`compare_file.pl`).

### Dependencies
- Runtime binaries/libs: `gpasswd`, shell utilities (`diff`, `cat`, `rm`).
- Test infrastructure: shared config/log scripts, `open_RDWR_failure.so`, `compare_file.pl`.
- Golden stderr file: `data/gpasswd.err` (not shown here).

### Integration Role
Part of shadow’s failure-regression suite; validates error-path correctness for `gpasswd` when critical auth DB file access fails, including:
- proper non-zero return code,
- stable user-facing error message,
- no unintended file mutations.

### Risks
- Error message check is strict; localization or wording changes can fail test without functional regression.
- Hardcoded expectation `status=1` may break if project error-code policy changes.
- `LD_PRELOAD`-based fault injection can be environment-sensitive (linker/security settings).
- Relies on write permissions and isolated `/etc/*` test staging behavior from harness.

### Study Notes
- Inspect `open_RDWR_failure.so` to verify failure mode (errno used, scope of interception).
- Review `data/gpasswd.err` to understand exact expected diagnostics contract.
- Compare sibling `gpasswd` failure tests to see whether status/message conventions are consistent across failure classes.

