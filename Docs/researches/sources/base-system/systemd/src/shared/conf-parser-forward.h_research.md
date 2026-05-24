# Research: sources/base-system/systemd/src/shared/conf-parser-forward.h

Source group: `group-008806-f42be7477f38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/shared/bus-wait-for-units.c`
- **Purpose**: Async/synchronous helper to wait for one or more systemd units to reach target states over D-Bus.
- **Important symbols/config**:
  - `BusWaitForUnits`, `WaitForItem` state holders.
  - Flags gate completion logic: `BUS_WAIT_FOR_MAINTENANCE_END`, `BUS_WAIT_FOR_INACTIVE`, `BUS_WAIT_NO_JOB`, `BUS_WAIT_REFFED`.
  - `bus_wait_for_units_run()` drives an event loop with `sd_bus_process()`/`sd_bus_wait()`.
- **Dependencies**: `sd-bus`, `bus-map-properties`, `unit-def` (unit→D-Bus path), hashmap, systemd logging/util macros.
- **Integration role**: Shared primitive for tools/services that need reliable “wait until unit settled” behavior, including failure aggregation and per-unit callback notification.
- **Risks**:
  - Lifetime coupling between callbacks and item free path is subtle; callback reentrancy assumptions matter.
  - D-Bus disconnect clears all pending waits as failures.
  - Uses async `Ref`/`Unref`; failures are logged/ignored on cleanup.
- **Study notes**:
  - Read `wait_for_item_check_ready()` first; it encodes completion semantics.
  - `GetAll` + `PropertiesChanged` dual path ensures initial snapshot + updates.

### FILE: `sources/base-system/systemd/src/shared/bus-wait-for-units.h`
- **Purpose**: Public API for unit-wait helper.
- **Important symbols/config**:
  - `BusWaitForUnitsState` (`SUCCESS`, `FAILURE`, `RUNNING`).
  - `BusWaitForUnitsFlags` target-condition bitmask.
  - API: `new/add_unit/run/state/free`.
- **Dependencies**: Forward-declared shared types (`sd_bus`, `bool`, cleanup macro infra).
- **Integration role**: Contract used by callers to register waits and run until completion.
- **Risks**: Caller must pass at least one target bit (`_BUS_WAIT_FOR_TARGET` assertion in `.c`).

---

### FILE: `sources/base-system/systemd/src/shared/calendarspec.c`
- **Purpose**: Parse, normalize, validate, stringify, and evaluate cron-like calendar expressions; compute next elapse time.
- **Important symbols/config**:
  - Core structs: `CalendarSpec`, `CalendarComponent` chains.
  - Bounds/constants: `MIN_YEAR=1970`, `MAX_YEAR=2199`, `CALENDARSPEC_COMPONENTS_MAX=240`, `MAX_CALENDAR_ITERATIONS=1000`.
  - Supports shorthands (`hourly`, `weekly`, etc.), ranges/repeats, weekday sets, `@UNIXTIME`, timezone suffixes.
- **Dependencies**: time helpers (`localtime_or_gmtime_usec`, `mktime_or_timegm_usec`), parsing helpers, memstream, string/strv utilities.
- **Integration role**: Shared engine behind timer/calendar scheduling semantics in systemd.
- **Risks**:
  - Calendar search logic is complex; DST/normalization edge cases are explicitly handled and still delicate.
  - Infinite-loop avoidance returns `-EDEADLK` after iteration cap.
  - Timezone handling mutates process TZ env in `calendar_spec_next_usec()` path.
- **Study notes**:
  - For behavior, follow `calendar_spec_from_string()` → `calendar_spec_normalize()` → `calendar_spec_valid()` → `find_next()`.
  - End-of-month (`~`) handling is special and flows through `find_end_of_month()`.

### FILE: `sources/base-system/systemd/src/shared/calendarspec.h`
- **Purpose**: Type/API definition for calendar specs.
- **Important symbols/config**:
  - `CalendarSpec` fields: weekday bitmap, UTC/DST/timezone, component chains.
  - API: `from_string`, `to_string`, `valid`, `next_usec`, `free`.
- **Dependencies**: shared forward declarations (`usec_t`, bool, cleanup macros).
- **Integration role**: Stable interface for scheduling consumers.
- **Risks**: Struct is pointer-rich; ownership and normalization expectations are in `.c`.

---

### FILE: `sources/base-system/systemd/src/shared/cgroup-setup.c`
- **Purpose**: Create/manage cgroups, attach/migrate PIDs, set delegation permissions, enable controllers.
- **Important symbols/config**:
  - Parsing: `cg_weight_parse`, `cg_cpu_weight_parse` (`idle` special case).
  - Tree operations: `cg_create`, `cg_trim`, `cg_attach`, `cg_migrate`.
  - Delegation/access: `cg_set_access`, `cg_set_access_recursive`.
  - Controller toggling: `cg_enable` with returned effective mask.
- **Dependencies**: cgroup path/util helpers, recurse-dir walker, set utilities, fs/file I/O, PID utilities.
- **Integration role**: Core shared cgroup-v2 manipulation layer used by higher-level unit/runtime code.
- **Risks**:
  - Racey environment (cgroups/processes disappear concurrently) is handled but can produce partial success.
  - `cg_migrate` loops until stable; depends on robust pid parsing and kernel-thread filtering.
  - `cg_enable` semantics around disable failures (`-EBUSY`) are nuanced.
- **Study notes**:
  - Understand `cg_enable()` return mask behavior; it reports actual enabled state, not just requested mask.
  - Threaded cgroup mode path returns `-EUCLEAN` on unsupported `cgroup.procs` access.

### FILE: `sources/base-system/systemd/src/shared/cgroup-setup.h`
- **Purpose**: Public declarations for cgroup setup/migration functions.
- **Important symbols/config**: Function set for parse/create/attach/access/enable/migrate/legacy-detection.
- **Dependencies**: shared-forward cgroup typedefs.
- **Integration role**: Interface boundary for callers in other shared/unit code.
- **Risks**: API consumers must interpret tri-state return conventions correctly (`0/1/<0` patterns vary).

---

### FILE: `sources/base-system/systemd/src/shared/cgroup-show.c`
- **Purpose**: Render cgroup tree and member processes in terminal-friendly form; resolve cgroup paths from units/machines.
- **Important symbols/config**:
  - Tree printing: `show_cgroup_by_path`, `show_cgroup`.
  - PID rendering: dedupe/sort, cmdline truncation based on terminal width.
  - Optional metadata: delegation marker, cgroup ID, xattrs.
- **Dependencies**: cgroup util, process util, terminal/glyph/ANSI helpers, bus access for unit `ControlGroup`.
- **Integration role**: Shared backend for status/inspection UX (human-readable cgroup hierarchy output).
- **Risks**:
  - Recursive traversal can be expensive on large hierarchies.
  - Best-effort behavior logs and continues on many transient errors.
  - Display paths mix raw and unescaped names; logic relies on `cg_unescape`.
- **Study notes**:
  - Read `show_cgroup_by_path()` flow for branch/right glyph logic and lazy PID emission.
  - `show_cgroup_get_path_and_warn()` has machine-scope bus lookup branch vs local root branch.

### FILE: `sources/base-system/systemd/src/shared/cgroup-show.h`
- **Purpose**: API for cgroup display and path resolution helpers.
- **Important symbols/config**: Display functions and `show_cgroup_get_*_path_and_warn`.
- **Dependencies**: shared-forward types (`OutputFlags`, `sd_bus`, pid types).
- **Integration role**: Used by CLI/status components needing cgroup introspection output.

---

### FILE: `sources/base-system/systemd/src/shared/chown-recursive.c`
- **Purpose**: Recursively chown/chmod directory trees safely by FD, clearing ACL xattrs.
- **Important symbols/config**:
  - `path_chown_recursive`, `fd_chown_recursive`.
  - Internal `chown_one()` removes POSIX ACL xattrs before ownership/mode update.
  - Uses `O_PATH` pinning + reopen for race-resistant traversal.
- **Dependencies**: dirent/fd/path/stat helpers, xattr/user utilities.
- **Integration role**: Shared hardening utility for delegation/state-directory ownership setup.
- **Risks**:
  - Recursive operation can fail midway, leaving partial updates.
  - Shortcut optimization assumes subtree correctness if top dir matches.
- **Study notes**:
  - Key safety pattern: open child with `O_PATH|O_NOFOLLOW`, `fstat`, then recurse by fd.

### FILE: `sources/base-system/systemd/src/shared/chown-recursive.h`
- **Purpose**: Header for recursive chown APIs.
- **Important symbols/config**: path-based and fd-based entry points.
- **Integration role**: Small reusable ownership-fix interface.

---

### FILE: `sources/base-system/systemd/src/shared/clean-ipc.c`
- **Purpose**: Detect/remove IPC objects by UID/GID across SysV SHM/SEM/MSG and POSIX SHM/MQ.
- **Important symbols/config**:
  - Main entry: `clean_ipc_internal(uid,gid,rm)` (`rm=false` search mode).
  - Per-backend cleaners parse `/proc/sysvipc/*`, walk `/dev/shm`, `/dev/mqueue`.
  - Root UID/GID special-case: in search mode always “found”; in delete mode silently skipped.
- **Dependencies**: proc file parsing, dir traversal, sysv ipc syscalls, POSIX mqueue API.
- **Integration role**: Session/user cleanup logic for lingering IPC resources.
- **Risks**:
  - Parsing of kernel-provided text tables is format-sensitive.
  - Recursive deletion under `/dev/shm` can race with concurrent creators.
  - Return semantics combine success/error/found states; caller must handle carefully.
- **Study notes**:
  - Understand tri-state behavior differences between search and delete modes before reuse.

### FILE: `sources/base-system/systemd/src/shared/clean-ipc.h`
- **Purpose**: API for IPC cleanup/search by identity.
- **Important symbols/config**: `clean_ipc_internal`, `clean_ipc_by_uid/gid`, inline `search_ipc`.
- **Integration role**: Thin facade around backend scanner/remover.

---

### FILE: `sources/base-system/systemd/src/shared/clock-util.c`
- **Purpose**: RTC timezone mode helpers (`/etc/adjtime`) and kernel timezone sync.
- **Important symbols/config**:
  - `clock_is_localtime()` reads third adjtime line (`LOCAL` vs default UTC).
  - `clock_set_timezone()` computes local offset and calls `settimeofday(NULL,&tz)`.
- **Dependencies**: file I/O helpers, time conversion utilities.
- **Integration role**: Boot/time-sync plumbing where RTC-localtime setups require kernel tz setup.
- **Risks**:
  - `settimeofday` requires privileges and can warp system clock on first call (documented behavior).
  - Missing/short adjtime defaults to UTC, which may surprise misconfigured systems.
- **Study notes**: This file intentionally stays small; policy is encoded in comments.

### FILE: `sources/base-system/systemd/src/shared/clock-util.h`
- **Purpose**: Decls and constants for clock epoch/timesync files.
- **Important symbols/config**: `EPOCH_CLOCK_FILE`, `TIMESYNCD_CLOCK_FILE(_DIR)`.
- **Integration role**: Shared constants for time-related components.

---

### FILE: `sources/base-system/systemd/src/shared/color-util.c`
- **Purpose**: RGB↔HSV conversion helpers.
- **Important symbols/config**:
  - `rgb_to_hsv(double 0..1)` outputs H/S/V with S,V in percent; hue may be `NAN`.
  - `hsv_to_rgb(h 0..360, s/v 0..100)` outputs 8-bit RGB.
- **Dependencies**: basic math macros/util.
- **Integration role**: Shared color conversion utility for components that need numeric color transforms.
- **Risks**:
  - Floating-point rounding/truncation to `uint8_t` (no explicit clamp/round).
  - Hue `NAN` handling must be respected by callers for achromatic colors.
- **Study notes**: Sector-based HSV→RGB implementation is optimized and comment-documented.

### FILE: `sources/base-system/systemd/src/shared/color-util.h`
- **Purpose**: Header for color conversion functions.
- **Important symbols/config**: Prototypes only.
- **Integration role**: Reusable utility API.

---

### FILE: `sources/base-system/systemd/src/shared/common-signal.c`
- **Purpose**: Standard SIGRTMIN+18 control-signal handler for long-running services.
- **Important symbols/config**:
  - `sigrtmin18_handler()` dispatches command values (`ssi_int`) to actions.
  - Actions: log level/target switch, memory pressure handling, `malloc_info()` dump.
  - Optional `sigrtmin18_info.memory_pressure_handler` override.
- **Dependencies**: `sd-event`, signalfd info, logging, memstream, process-name lookup.
- **Integration role**: Uniform runtime-debug control plane across systemd daemons.
- **Risks**:
  - Asynchronous command surface; unknown/invalid commands are ignored with logs.
  - `malloc_info` path depends on glibc behavior and log volume.
- **Study notes**: Pair with header enum values to map external `kill -q` commands.

### FILE: `sources/base-system/systemd/src/shared/common-signal.h`
- **Purpose**: Command value definitions and handler interface for SIGRTMIN+18.
- **Important symbols/config**:
  - Command namespace blocks: log level (`0x100+`), log target (`0x200+`), memory (`0x300+`), private (`0x500+`).
  - `struct sigrtmin18_info` callback hook.
- **Integration role**: Shared convention so services expose consistent signal controls.

---

### FILE: `sources/base-system/systemd/src/shared/compare-operator.c`
- **Purpose**: Parse textual comparison operators and evaluate comparisons (version/string/fnmatch).
- **Important symbols/config**:
  - `parse_compare_operator()` table-driven parse with feature flags.
  - `test_order()` maps cmp result to boolean.
  - `version_or_fnmatch_compare()` handles string equality, fnmatch, version ordering (`strverscmp_improved`).
- **Dependencies**: `fnmatch`, string helpers.
- **Integration role**: Shared comparator backend for conditions and expression parsing.
- **Risks**:
  - Operator ambiguity handled by ordering; changes must preserve prefix precedence.
  - fnmatch errors map to `-EINVAL`.
- **Study notes**: Flags (`COMPARE_ALLOW_*`) are critical for parser context safety.

### FILE: `sources/base-system/systemd/src/shared/compare-operator.h`
- **Purpose**: Operator enums, parser flags, and helper predicates.
- **Important symbols/config**:
  - Distinct operator families: string, fnmatch, order.
  - Character sets: `COMPARE_OPERATOR_CHARS`, `...WITH_FNMATCH_CHARS`.
- **Integration role**: Shared expression grammar contract.

---

### FILE: `sources/base-system/systemd/src/shared/condition.c`
- **Purpose**: Implements evaluation of systemd `Condition*=`/`Assert*=` directives across many system/runtime dimensions.
- **Important symbols/config**:
  - `Condition` lifecycle (`condition_new/free`), single test (`condition_test`), list semantics (`condition_test_list`).
  - Large dispatch table mapping `ConditionType` to specialized testers.
  - String tables for condition/assert names and result names.
- **Dependencies**: extensive shared subsystems (cgroups, security modules, EFI, os-release, PSI, virtualization, IDs, proc cmdline, time, user/group, etc.).
- **Integration role**: Central gatekeeping logic for unit activation assertions/conditions.
- **Risks**:
  - Broad platform-dependent behavior and many filesystem/kernel interfaces; lots of “best effort” fallbacks.
  - Subtle semantics for trigger vs non-trigger and negation.
  - Parsing-heavy conditions (`Version`, `OSRelease`, `Firmware`, `Fraction`, PSI) are error-prone if modified.
- **Study notes**:
  - Start with `condition_test_list()` for overall semantics.
  - Then inspect specific testers relevant to your target directive; each has distinct fallback policy (fail-open vs fail-closed).
  - `ConditionFraction` uses machine-ID-keyed HMAC for stable rollout partitioning.

### FILE: `sources/base-system/systemd/src/shared/condition.h`
- **Purpose**: Public condition model and API.
- **Important symbols/config**:
  - Enums: `ConditionType`, `ConditionResult`.
  - Struct `Condition` includes trigger/negate bits and linked-list fields.
  - Helpers: test/list test, dump, string table lookups, `condition_takes_path()`.
- **Integration role**: Common type system used by parser/runtime for condition handling.
- **Risks**: Bitfield sizing assumptions (notably `ConditionType` and `ConditionResult` fields).

---

### FILE: `sources/base-system/systemd/src/shared/conf-parser-forward.h`
- **Purpose**: Forward declarations/macros for config parser callback signatures and section tracking.
- **Important symbols/config**:
  - `CONFIG_PARSER_ARGUMENTS` macro defining canonical parser argument list.
  - `ConfigParserCallback` typedef + `CONFIG_PARSER_PROTOTYPE(name)` convenience macro.
  - `ConfigSection` (`line`, `invalid`, `filename[]`).
  - `DEFINE_SECTION_CLEANUP_FUNCTIONS` macro for normal free vs “mark-invalid”.
- **Dependencies**: cleanup macros/assert.
- **Integration role**: Shared compile-time contract for config parsing code, reducing prototype drift.
- **Risks**:
  - Macro-heavy API can obscure call signatures and error flow.
  - `free_or_set_invalid` behavior depends on `section` ownership discipline.
- **Study notes**: Useful anchor file when tracing how parser callbacks are declared across subsystems.

