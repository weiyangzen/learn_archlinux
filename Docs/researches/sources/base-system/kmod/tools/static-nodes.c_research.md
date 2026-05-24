# Research: sources/base-system/kmod/tools/static-nodes.c

Source group: `group-003591-59effed77846`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/tools/COPYING`
- **Purpose**: Full text of GNU GPL v2 license governing distribution/modification terms for this toolset.
- **Important symbols/config**: Legal clauses only; no code symbols.
- **Dependencies**: Applies to source/binary redistribution workflows, especially packaging and downstream forks.
- **Integration role**: Repository compliance artifact; informs how files like `depmod`, `modprobe`, `insmod` may be redistributed.
- **Risks**: Operational risk is legal/compliance, not runtime. Missing or altered license text in distributions can create licensing violations.
- **Study notes**: Key sections for engineers are §2/§3 (derivatives + source obligations), §11/§12 (no warranty/liability).

### `sources/base-system/kmod/tools/depmod.c`
- **Purpose**: Implements `depmod` compatibility command to scan kernel modules, resolve symbol dependencies, detect cycles, and generate module index/output files (`modules.dep*`, `modules.alias*`, `modules.symbols*`, `modules.builtin*`, `modules.devname`).
- **Important symbols/config**:
  - Core structs: `cfg`, `depmod`, `mod`, `symbol`, trie/index structs (`index_node`, `index_value`).
  - Key CLI flags: `-a/-A/-b/-m/-o/-C/-E/-F/-e/-n/-P/-w`.
  - Config directives parsed: `search`, `override`, `external`, `exclude`.
  - Output callbacks centralized in `depmod_output()` with a depfile table.
- **Dependencies**:
  - Heavy `libkmod` usage for module metadata/symbols/deps.
  - Shared infra: `array`, `hash`, `strbuf`, tmpfile publish helpers, path helpers.
  - Filesystem layout assumptions around `MODULE_DIRECTORY/<kversion>`.
- **Integration role**: Producer of the module dependency/index database consumed by `modprobe` and related loaders; foundational for module autoload behavior.
- **Risks**:
  - Complex priority/override logic can mis-select duplicate module names.
  - Recursive directory walk and dependency graph logic are large bug surface (cycles, memory pressure, path-length handling).
  - Writes many generated files; partial/truncated output handling is present but still critical.
  - Config parsing tolerates/ignores some syntax issues; misconfig may silently change resolution behavior.
- **Study notes**:
  - Read in this order: CLI parse (`do_depmod`) → config load (`cfg_*`) → module discovery → symbol/dependency load → topo sort/cycle report → output writers.
  - The custom binary trie index format (`INDEX_MAGIC`, node masks) is central to `.bin` outputs.

### `sources/base-system/kmod/tools/insmod.c`
- **Purpose**: Implements `insmod` compatibility command to insert a module from an explicit file path.
- **Important symbols/config**:
  - Flags mapping: `-f`, `--force-modversion`, `--force-vermagic` to `KMOD_PROBE_*`.
  - `mod_strerror()` remaps select errno values to user-friendly kernel-module messages.
- **Dependencies**:
  - `libkmod`: `kmod_module_new_from_path`, `kmod_module_insert_module`.
  - Shared helpers: `options_from_array()`, logging setup.
- **Integration role**: Minimal direct loader; bypasses alias lookup logic of `modprobe`.
- **Risks**:
  - Force flags are explicitly dangerous.
  - Only path-based load; user confusion if passing aliases/names.
- **Study notes**: Good baseline for understanding low-level insertion flow before reading `modprobe.c`.

### `sources/base-system/kmod/tools/kmod.c`
- **Purpose**: Main multiplexer binary. Dispatches either native subcommands (`list`, `static-nodes`, `help`) or compatibility modes based on invoked program name/symlink (`modprobe`, `depmod`, etc.).
- **Important symbols/config**:
  - Command tables: `kmod_cmds[]`, `kmod_compat_cmds[]`.
  - Dispatch functions: `handle_kmod_commands()`, `handle_kmod_compat_commands()`.
- **Dependencies**:
  - `kmod.h` command interface.
  - `program_invocation_short_name` for symlink-mode detection.
- **Integration role**: Entry point glue binding all tool modules into one executable interface.
- **Risks**:
  - CLI behavior depends on argv[0]/symlink naming; packaging/symlink mistakes break compat command routing.
- **Study notes**: Understand this file first when mapping command ownership across `tools/`.

### `sources/base-system/kmod/tools/kmod.h`
- **Purpose**: Shared tool-level interface header.
- **Important symbols/config**:
  - `struct kmod_cmd` command contract.
  - Extern declarations for all compat/native command handlers.
  - Inline `kmod_version()` prints `PACKAGE`, `VERSION`, `KMOD_FEATURES`.
- **Dependencies**: Includes shared macro utilities and local `log.h`, `opt.h`.
- **Integration role**: Common ABI between dispatcher and command implementation units.
- **Risks**: Header inclusion order/coupling (`log.h` includes `kmod.h`) can be fragile if refactored.
- **Study notes**: Central map of available commands.

### `sources/base-system/kmod/tools/kmod.pc.in`
- **Purpose**: Template metadata file (pkg-config style) for install-time substitution.
- **Important symbols/config**: `@prefix@`, `@sysconfdir@`, `@module_directory@`, compression/signature feature vars, `@VERSION@`.
- **Dependencies**: Build system substitution pipeline.
- **Integration role**: Publishes install/config metadata for downstream consumers.
- **Risks**: Incorrect substitution leads to wrong packaging metadata, not runtime module logic failures.
- **Study notes**: Short but useful for identifying compile-time feature exposure.

### `sources/base-system/kmod/tools/log.c`
- **Purpose**: Logging backend used by tools and bridged into libkmod log callback.
- **Important symbols/config**:
  - Global behavior: `log_use_syslog`, `log_priority`.
  - `log_kmod()` callback for libkmod logging.
  - Priority macros translated to strings via `prio_to_str()`.
- **Dependencies**:
  - `syslog` APIs.
  - `kmod_set_log_priority`, `kmod_set_log_fn`.
- **Integration role**: Ensures consistent formatting and destination (stderr/syslog) across commands.
- **Risks**:
  - `log_printf()` exits on `LOG_CRIT` and above; critical logs are control-flow significant.
  - Debug/non-debug output format diverges (`ENABLE_DEBUG`).
- **Study notes**: Important for interpreting how `ERR/CRIT/WRN` macros affect execution.

### `sources/base-system/kmod/tools/log.h`
- **Purpose**: Logging API and severity macros.
- **Important symbols/config**: `CRIT/ERR/WRN/INF/DBG` macros map to `log_printf()`.
- **Dependencies**: syslog priorities, `kmod.h`.
- **Integration role**: Uniform logging surface across all command implementations.
- **Risks**: Macro use can hide side effects (notably `CRIT` path exits).
- **Study notes**: Check this before tracing any error path in tool sources.

### `sources/base-system/kmod/tools/lsmod.c`
- **Purpose**: Implements `lsmod` compat command and native `list` command to print currently loaded modules.
- **Important symbols/config**:
  - Output header and formatting mirror classic `lsmod`.
  - Uses `kmod_module_get_refcnt`, `kmod_module_get_size`, holders iteration.
- **Dependencies**: `kmod_module_new_from_loaded()` and related module list APIs.
- **Integration role**: Runtime inspection tool; no write-side effects.
- **Risks**: Mostly output/reporting errors; low algorithmic complexity.
- **Study notes**: Straightforward read; good example of list traversal/unref discipline.

### `sources/base-system/kmod/tools/modinfo.c`
- **Purpose**: Implements `modinfo` compat command for module metadata queries by name, alias, or filename.
- **Important symbols/config**:
  - Filter options map to `field` (`-a/-d/-l/-p/-n/-F`), separator control (`-0`).
  - `parm`/`parmtype` merge logic via `struct param` and `process_parm()`.
  - Base dir/version overrides: `-b`, `-k`.
- **Dependencies**:
  - `libkmod` metadata lookup APIs (`new_from_name_lookup`, `new_from_lookup`, `get_info`).
  - Filesystem checks for path-vs-alias decision.
- **Integration role**: Introspection interface for module metadata consumers and scripts.
- **Risks**:
  - Parameter parsing assumes `name:value` format; malformed data logs warnings.
  - Global statics (`separator`, `field`) are simple but non-reentrant.
- **Study notes**: `modinfo_do()` is the core routine; wrappers only choose lookup mode.

### `sources/base-system/kmod/tools/modprobe.c`
- **Purpose**: Full-featured `modprobe` compat implementation: insert/remove modules, dependency-aware actions, config dump, symbol export/version reporting, alias resolution.
- **Important symbols/config**:
  - Many global mode flags (`dry_run`, `do_show`, `force`, `ignore_loaded`, `use_blacklist`, etc.).
  - Major flows: `insmod*`, `rmmod*`, `show_config`, `show_modversions`, `show_exports`.
  - Env interaction: parses/appends `MODPROBE_OPTIONS`.
  - Command execution hook: `command_do()` for install/remove commands from config.
- **Dependencies**:
  - Deep `libkmod` usage: lookup/probe/softdeps/dependencies/holders/config iterators/index dumping.
  - Shared option-string builder (`options_from_array`), logging, time/backoff utilities.
- **Integration role**: Primary operational interface for dynamic module management; consumer of depmod-generated indexes/config.
- **Risks**:
  - Global mutable state and many option interactions increase behavior complexity.
  - `system()` execution of configured commands introduces security/quoting and operational risk.
  - Env option prepending parser handles quotes manually; edge-case parsing bugs possible.
  - Remove logic with holders/wait/backoff can be subtle under races.
- **Study notes**:
  - Split study into modes: query (`--show-*`) vs insert vs remove.
  - Trace flag-building for `kmod_module_probe_insert_module()` and `kmod_module_remove_module()` carefully.

### `sources/base-system/kmod/tools/opt.c`
- **Purpose**: Builds a single module options string from argv fragments.
- **Important symbols/config**: `options_from_array()`; auto-quotes values containing spaces after `=`.
- **Dependencies**: Standard libc + logging macro for OOM path.
- **Integration role**: Shared helper used by `insmod`/`modprobe` to pass options downstream.
- **Risks**:
  - Minimal quoting logic (spaces only) may not cover all shell-sensitive characters.
  - Realloc growth and string assembly are correct but performance is O(total length), acceptable for CLI use.
- **Study notes**: Small utility with high reuse; worth validating against tricky option inputs.

### `sources/base-system/kmod/tools/opt.h`
- **Purpose**: Declaration header for option-string helper.
- **Important symbols/config**: `int options_from_array(char **args, int nargs, char **output);`
- **Dependencies**: Consumed via `kmod.h`.
- **Integration role**: Thin interface layer.
- **Risks**: None beyond caller memory ownership contract (`output` must be freed).
- **Study notes**: Pair with `opt.c` for ownership semantics.

### `sources/base-system/kmod/tools/rmmod.c`
- **Purpose**: Implements `rmmod` compatibility command for module removal.
- **Important symbols/config**:
  - `check_module_inuse()` checks builtin state, holders, and refcount before removal unless forced.
  - Flags: `-f` maps to `KMOD_REMOVE_FORCE`.
- **Dependencies**:
  - `libkmod` module creation/removal APIs.
  - `strbuf` used to format holder list.
- **Integration role**: Simpler direct remove tool compared with broader remove flow in `modprobe -r`.
- **Risks**:
  - Forced removal can destabilize system.
  - Behavior differs from `modprobe -r` (less dependency/softdep orchestration), which may surprise users.
- **Study notes**: Useful contrast to `modprobe` remove path for policy differences.

### `sources/base-system/kmod/tools/static-nodes.c`
- **Purpose**: Implements `kmod static-nodes` command to read `modules.devname` for current kernel and emit static device-node definitions in multiple formats.
- **Important symbols/config**:
  - Output format strategy via `struct static_nodes_format` (`human`, `tmpfiles`, `devname`).
  - Options: `-f/--format`, `-o/--output`.
- **Dependencies**:
  - Reads `MODULE_DIRECTORY/<uname -r>/modules.devname`.
  - Uses shared util for parent directory creation.
- **Integration role**: Bridge from module metadata to persistent `/dev` node provisioning workflows (especially tmpfiles).
- **Risks**:
  - Input parsing trusts line structure; malformed entries are reported per-line.
  - If `modules.devname` missing, behavior is warning + success (could mask expected data absence in automation).
- **Study notes**: Format abstraction is clean; easy extension point for new output targets.

