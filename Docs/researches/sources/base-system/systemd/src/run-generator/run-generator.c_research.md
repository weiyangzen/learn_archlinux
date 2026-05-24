# Research: sources/base-system/systemd/src/run-generator/run-generator.c

Source group: `group-008801-2c28eabbfe52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/run-generator/meson.build`

### Purpose
Build-system registration for the `systemd-run-generator` executable, wiring it into systemd’s generator binary set.

### Important Symbols / Configuration
- `executables += [ ... ]`: appends a new executable target.
- `generator_template + { ... }`: reuses shared generator build defaults.
- `'name': 'systemd-run-generator'`: final binary name.
- `'sources': files('run-generator.c')`: single source file for this target.

### Dependencies
- Implicitly depends on Meson variables/macros defined elsewhere:
  - `executables`
  - `generator_template`
- Source dependency: `run-generator.c`.

### Integration Role
- Makes this generator part of the systemd build output so it can run in generator phase during boot and produce transient units based on kernel cmdline.

### Risks
- If `generator_template` behavior changes, runtime/install characteristics of this generator may change without touching this file.
- Very thin file; breakage here is mostly naming/path mismatch risk.

### Study Notes
- Start from `generator_template` definition to understand compile flags, install dir, and generator lifecycle integration.


## FILE: `sources/base-system/systemd/src/run-generator/run-generator.c`

### Purpose
Implements a systemd generator that reads kernel command line options and generates:
- `kernel-command-line.service` (oneshot service with `ExecStart=` lines from `systemd.run=...`)
- `kernel-command-line.target`
- a symlink redirecting `default.target` to `kernel-command-line.target`.

This effectively allows boot-time command execution specified on kernel cmdline.

### Important Symbols / Configuration
- Global args:
  - `arg_dest`: generator output directory.
  - `arg_commands`: collected `systemd.run` values (string vector).
  - `arg_success_action`, `arg_failure_action`: optional unit actions.
- Cleanup hooks:
  - `STATIC_DESTRUCTOR_REGISTER(...)` for automatic memory cleanup.
- `parse()`:
  - Accepts keys:
    - `systemd.run`
    - `systemd.run_success_action`
    - `systemd.run_failure_action`
  - Uses strict missing-value checks and string duplication helpers.
- `generate()`:
  - No-op when both commands empty and no success action.
  - Writes unit metadata (`SourcePath=/proc/cmdline`, manpage docs).
  - Defaults actions to `exit` unless explicitly `"none"` (suppresses emission).
  - Emits one `ExecStart=` per `systemd.run` entry after `specifier_escape()`.
  - Creates `kernel-command-line.target` requiring/ordering after the service.
  - Redirects `SPECIAL_DEFAULT_TARGET` via `generator_add_symlink(...)`.
- `run()`:
  - Parses `/proc/cmdline` with flags:
    - `PROC_CMDLINE_RD_STRICT`
    - `PROC_CMDLINE_STRIP_RD_PREFIX`
  - Parse errors are warnings; generation still attempted.

### Dependencies
- Internal systemd utility headers:
  - cmdline parsing: `proc-cmdline.h`
  - generator helpers: `generator.h`
  - unit special names: `special.h`
  - escaping/string/memory/logging/file I/O helpers.
- Runtime dependency on `/proc/cmdline`.
- Produces systemd unit/target files in generator output dir.

### Integration Role
- Hooks into systemd generator framework (`DEFINE_MAIN_GENERATOR_FUNCTION(run)`).
- Alters default boot target flow by pointing `default.target` to generated target when active.
- Bridges kernel boot params into early userspace service execution.

### Risks
- Boot behavior impact is high: redirecting `default.target` can significantly alter startup path.
- Inputs come from kernel cmdline; malformed or unsafe command content risk is mitigated partly by `specifier_escape`, but operational risk remains (arbitrary commands configured at boot).
- Silent partial behavior: cmdline parse failure only logs warning and continues.
- Action defaults (`exit`) may cause shutdown/exit semantics if user sets only action keys.

### Study Notes
- Confirm exact semantics of `SuccessAction=` / `FailureAction=` values and default `exit` behavior in systemd unit docs.
- Inspect `specifier_escape()` guarantees to evaluate command injection/surprise parsing boundaries.
- Trace when generators run and precedence with other generators that also affect `default.target`.

