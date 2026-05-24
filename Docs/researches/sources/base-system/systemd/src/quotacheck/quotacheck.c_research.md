# Research: sources/base-system/systemd/src/quotacheck/quotacheck.c

Source group: `group-008779-3b67bcd7465f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/quotacheck/meson.build`

### Purpose
Build-system entry that registers the `systemd-quotacheck` helper executable in systemd’s `libexec` targets.

### Important symbols / configuration
- `libexec_template + { ... }`: extends standard libexec target settings.
- `'name': 'systemd-quotacheck'`: output binary name.
- `'conditions': ['ENABLE_QUOTACHECK']`: compile/install is gated by Meson feature toggle.
- `'sources': files('quotacheck.c')`: single translation unit.

### Dependencies
- Depends on Meson build framework and systemd’s internal `libexec_template` conventions.
- Runtime dependency details are not declared here; this file only wires target creation.

### Integration role
- Connects `quotacheck.c` into the repository-wide build graph.
- Ensures quotacheck logic is optional and only present when quota-check support is enabled.

### Risks
- If `ENABLE_QUOTACHECK` is off, no binary is produced; downstream units/scripts must tolerate missing helper.
- Misconfigured condition naming would silently exclude functionality at build time.

### Study notes
- Cross-check where `ENABLE_QUOTACHECK` is defined and how distro/build presets set it.
- Verify service/unit files conditionally reference this binary in matching way.

---

## `sources/base-system/systemd/src/quotacheck/quotacheck.c`

### Purpose
Implements `systemd-quotacheck`: a small control wrapper that decides whether to run the external `quotacheck` tool and then executes it safely via fork/exec.

### Important symbols / configuration
- `QuotaCheckMode`:
  - `QUOTA_CHECK_AUTO` (default),
  - `QUOTA_CHECK_FORCE`,
  - `QUOTA_CHECK_SKIP`.
- `arg_mode`: global mode state, initialized to `AUTO`.
- `quota_check_mode_table` + `DEFINE_PRIVATE_STRING_TABLE_LOOKUP_FROM_STRING(...)`:
  string-to-enum conversion for `auto|force|skip`.
- Kernel cmdline parsing:
  - `quotacheck.mode=<value>`
  - legacy/boolean `forcequotacheck` (no value) => force.
- Credential parsing:
  - reads credential `"quotacheck.mode"` via `read_credential(...)`.
- AUTO behavior gate:
  - only runs if `/run/systemd/quotacheck` exists (marker created by `systemd-fsck` per comment).
- Execution path:
  - optional positional arg = specific filesystem path.
  - otherwise runs all filesystems (`-anug`), path mode uses `-nug`.
  - binary path comes from `QUOTACHECK` macro.
- Process launch:
  - `pidref_safe_fork(... FORK_WAIT ...)` then `execv(...)` in child.

### Dependencies
- Internal systemd utility headers:
  - logging (`log.h`),
  - cmdline parsing (`proc-cmdline.h`),
  - credentials (`creds-util.h`),
  - safe forking (`process-util.h`),
  - string helpers/tables.
- External runtime command: `quotacheck` (resolved by `QUOTACHECK` compile-time constant).
- Integration file marker from `systemd-fsck`: `/run/systemd/quotacheck`.

### Integration role
- Acts as policy layer between boot-time state and actual quota scan execution.
- Consumes configuration from two channels (kernel cmdline + credentials), then conditionally invokes checker.
- Designed to reduce unnecessary quota checks during normal boot unless forced or fsck signaled corrections.

### Risks
- Invalid mode strings are logged and ignored, potentially falling back to unintended default behavior.
- Credential value is parsed after cmdline parse, so credential can override cmdline-derived mode (important precedence behavior).
- In AUTO, any failure checking marker path (except `ENOENT`) is only warning-level and then exits without check.
- Child `execv` failure maps to generic `_exit(EXIT_FAILURE)`; detailed cause may rely on fork logging context.

### Study notes
- Confirm exact precedence expectations between cmdline and credentials in surrounding docs/unit policy.
- Trace definition of `QUOTACHECK` macro to ensure expected binary path in target distro.
- Review callers (service/unit) to see when optional path argument is supplied versus global scan mode.

