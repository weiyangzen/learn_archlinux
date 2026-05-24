# Research: sources/base-system/systemd/src/core/unit-dependency-atom.h

Source group: `group-008620-770cce5fe33f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/core/swap.c`
- **Purpose:** Implements the `.swap` unit type state machine, activation/deactivation flow (`swapon`/`swapoff`), and reconciliation against kernel truth from `/proc/swaps`.
- **Important symbols/config:** `SwapState`→`UnitActiveState` translation table, `SWAP_STATE_WITH_PROCESS()`, `swap_vtable`, `swap_process_proc_swaps()`, `swap_enter_*()` transitions, `swap_add_default_dependencies()` with `_netdev` handling.
- **Dependencies:** Core unit/job manager APIs, `sd-event` timers/IO, `sd-device` devlinks, fstab option parsing, exec/cgroup/kill context helpers, D-Bus property hooks (`bus_swap_*`).
- **Integration role:** Bridges static config (`.swap` units) and runtime kernel swap table, manages aliases for same block device (`swaps_by_devnode` + `same_devnode` list), and emits lifecycle/serialization data for reexec.
- **Risks:** Complex state transitions around SIGTERM/SIGKILL timeouts; duplicate-path handling for same swap backing device; ordering sensitivity with network swap (`_netdev`) and shutdown; behavior differs in containers/user manager.
- **Study notes:** Track the lifecycle path `swap_start()` → `swap_enter_activating()` → `swap_sigchld_event()` and compare with `/proc/swaps` refresh path to understand race avoidance.

## FILE: `sources/base-system/systemd/src/core/swap.h`
- **Purpose:** Declares swap-unit data model and public hooks used by core manager/device paths.
- **Important symbols/config:** `SwapExecCommand`, `SwapResult`, `SwapParameters`, main `Swap` struct fields (`what`, `devnode`, proc/fragment parameters, control pid/cmd, timer source, same-devnode list).
- **Dependencies:** Extends `Unit` with exec/kill/cgroup runtime contexts and pid tracking.
- **Integration role:** Shared contract between `swap.c`, D-Bus property layer, and manager device event handlers.
- **Risks:** Bitfield flags (`from_proc_swaps`, `just_activated`) drive reconciliation logic; misuse can desync perceived vs actual swap state.
- **Study notes:** Map each struct field to where it is mutated in `swap.c` (especially `from_proc_swaps`, `parameters_*`, `control_*`).

## FILE: `sources/base-system/systemd/src/core/system.conf.in`
- **Purpose:** Template for system manager defaults (`[Manager]`) rendered at build/install time.
- **Important symbols/config:** Defaults for logging, watchdogs, global timeouts, accounting, resource limits, start-limit policy, pressure/OOM policy, and `DefaultMemoryZSwapWriteback`.
- **Dependencies:** Uses Meson-substituted placeholders like `{{DEFAULT_TIMEOUT_SEC}}`, `{{HIGH_RLIMIT_NOFILE}}`.
- **Integration role:** Baseline config read by PID1; drop-ins or `/etc/systemd/system.conf` override these values.
- **Risks:** Operators may assume commented defaults are active runtime values without checking generated config and drop-ins.
- **Study notes:** Cross-check with `systemd-analyze cat-config systemd/system.conf` when validating behavior.

## FILE: `sources/base-system/systemd/src/core/systemd.pc.in`
- **Purpose:** pkg-config metadata template exposing install paths and UID/GID range constants to downstream builds.
- **Important symbols/config:** Compatibility aliases (`root_prefix`/`rootprefix`), unit/generator/search paths, tmpfiles/sysusers/sysctl dirs, dynamic/system UID/GID bounds, `Version`/`URL`.
- **Dependencies:** Build-time substitutions (`{{PREFIX_NOSLASH}}`, `{{PROJECT_VERSION}}`, etc.).
- **Integration role:** External projects use `pkg-config systemd` to discover canonical directories and policy constants.
- **Risks:** Path alias compatibility can hide stale downstream assumptions; mixed legacy/new variable names may cause confusion.
- **Study notes:** Distinguish `*_dir` (single directory) vs `*_path` (search path list).

## FILE: `sources/base-system/systemd/src/core/taint.c`
- **Purpose:** Computes runtime “taint” tags describing non-ideal host/runtime conditions.
- **Important symbols/config:** `taint_strv()`, `taint_string()`, `short_uid_gid_range()`, checks for merged-usr layout, local RTC, support-ended OS, old kernel baseline, overflow uid/gid values, short userns ranges.
- **Dependencies:** Filesystem/link checks, os-release helpers, uname, UID range parsing in user namespaces.
- **Integration role:** Produces diagnostic tags for logs/status reporting about environment quality.
- **Risks:** Heuristic checks depend on symlink canonical forms and kernel/userns support; false positives possible in custom layouts.
- **Study notes:** Compare each tag trigger to its expected operational impact before treating it as actionable fault.

## FILE: `sources/base-system/systemd/src/core/taint.h`
- **Purpose:** Minimal API declaration for taint generation.
- **Important symbols/config:** `taint_strv()`, `taint_string()`.
- **Dependencies:** None beyond callers and `taint.c`.
- **Integration role:** Allows other core modules to fetch taint as vector or colon-joined string.
- **Risks:** Caller ownership expectations (`char**`/`char*` allocations) must be followed.
- **Study notes:** Verify free semantics at call sites.

## FILE: `sources/base-system/systemd/src/core/target.c`
- **Purpose:** Implements `.target` unit behavior (lightweight grouping/synchronization units).
- **Important symbols/config:** `target_set_state()`, `target_add_default_dependencies()`, `target_start()/stop()`, serialization handlers, `target_vtable`.
- **Dependencies:** Core unit loader/dependency APIs, D-Bus signal emission, special targets (`shutdown.target`).
- **Integration role:** Adds implicit ordering defaults and shutdown conflict for non-shutdown targets.
- **Risks:** Automatic dependency injection can interact with manual ordering; cycle risks are handled later in transaction logic.
- **Study notes:** Targets do not execute processes; state transitions are purely logical.

## FILE: `sources/base-system/systemd/src/core/target.h`
- **Purpose:** Defines `Target` unit struct and cast/vtable hooks.
- **Important symbols/config:** `Target { Unit meta; TargetState state, deserialized_state; }`.
- **Dependencies:** Core `Unit` type and `TargetState` enum.
- **Integration role:** Structural contract for target implementation and generic unit engine.
- **Risks:** Minimal; correctness mostly depends on `target.c` state handling.
- **Study notes:** Useful as a baseline “simple unit type” reference when reading more complex units.

## FILE: `sources/base-system/systemd/src/core/timer.c`
- **Purpose:** Implements `.timer` unit scheduling, persistence, randomization, and trigger job dispatch.
- **Important symbols/config:** `timer_enter_waiting()`, dual event sources (monotonic/realtime), `TimerBase` handling (`On*Sec`, `OnCalendar`), `Persistent=`, `RandomizedDelaySec` + fixed delay hash, `DeferReactivation=`, time/timezone change hooks.
- **Dependencies:** Calendar parser, manager job queue, sd-event timers, activation-details serialization, filesystem stamp file I/O.
- **Integration role:** Calculates next elapse, starts trigger unit jobs, records last trigger timestamps, and rehydrates across reload/reexec.
- **Risks:** Time math complexity (clock shifts, boot rebasing, random offsets), subtle behavior in containers and clock jumps, persistent stamp files in future time.
- **Study notes:** Read scheduling logic in three passes: value base selection, next-elapse aggregation, then event-source programming.

## FILE: `sources/base-system/systemd/src/core/timer.h`
- **Purpose:** Declares timer data model, value list entries, and activation-details payload.
- **Important symbols/config:** `TimerBase`, `TimerValue`, `TimerResult`, `Timer` struct flags (`persistent`, `wake_system`, `fixed_random_delay`, `defer_reactivation`), `TIMER_MONOTONIC_CLOCK()`.
- **Dependencies:** Core unit and timestamp types.
- **Integration role:** Shared type contract for timer core + D-Bus property layer.
- **Risks:** `TimerValue.disabled` and `last_trigger` semantics are critical for one-shot and unit-state-based timers.
- **Study notes:** Map enum values to parser/property code paths to understand how unit file directives populate `values`.

## FILE: `sources/base-system/systemd/src/core/transaction.c`
- **Purpose:** Builds, normalizes, verifies, and applies job transactions (dependency expansion, cycle handling, merge/conflict resolution).
- **Important symbols/config:** `transaction_activate()` multi-step pipeline, `transaction_add_job_and_dependencies()`, cycle detection in `transaction_verify_order_one()`, merge logic, impact minimization, destructive checks.
- **Dependencies:** Job/unit manager internals, dependency atoms, bus errors, logging/message IDs, set/hashmap utilities.
- **Integration role:** Core orchestration engine translating high-level job requests into safe executable job graphs.
- **Risks:** Algorithmic complexity and subtle semantics around anchor relevance, graceful stop propagation, isolate behavior, and cycle-breaking deletion choices.
- **Study notes:** Follow `transaction_activate()` step-by-step; each stage intentionally mutates graph and may require rescans (`-EAGAIN` loops).

## FILE: `sources/base-system/systemd/src/core/transaction.h`
- **Purpose:** Public interface for transaction lifecycle and recursive job insertion.
- **Important symbols/config:** `Transaction` struct (`jobs`, `anchor_job`, `irreversible`, `id`), `TransactionAddFlags`, API entry points (`transaction_add_job_and_dependencies`, `transaction_activate`, isolate/trigger helpers).
- **Dependencies:** Core forward declarations and job/unit enums.
- **Integration role:** Contract used by manager/job APIs to construct and commit transactions.
- **Risks:** Flag combinations can materially change semantics (`IGNORE_ORDER`, `REENQUEUE_ANCHOR`, stop propagation modes).
- **Study notes:** Treat flags as policy toggles layered atop the same graph-building primitive.

## FILE: `sources/base-system/systemd/src/core/unit-dependency-atom.c`
- **Purpose:** Maps high-level dependency types to low-level atomic behavior bitmasks and offers reverse best-effort lookup.
- **Important symbols/config:** `atom_map[]`, `unit_dependency_to_atom()`, `unit_dependency_from_unique_atom()` with subset/superset caveats.
- **Dependencies:** `UnitDependency` and `UnitDependencyAtom` enums.
- **Integration role:** Foundation for transaction expansion and dependency behavior decisions across unit types.
- **Risks:** Reverse mapping is intentionally non-total; adding new dependency types requires synchronized updates or introspection degrades.
- **Study notes:** This file is the semantic bridge between unit file directives and runtime scheduling effects.

## FILE: `sources/base-system/systemd/src/core/unit-dependency-atom.h`
- **Purpose:** Defines the atomic dependency behavior flags.
- **Important symbols/config:** 36-bit mask enum including pull-in, propagation, retroactive reactions, default-target queueing, and 1:1 metadata atoms.
- **Dependencies:** Used across dependency processing and transaction construction.
- **Integration role:** Shared vocabulary for precise dependency semantics beyond user-facing types.
- **Risks:** Bitmask growth/order changes can impact serialization/debug assumptions.
- **Study notes:** Comments encode behavioral intent; keep them aligned when extending atoms.

## FILE: `sources/base-system/systemd/src/core/unit-printf.c`
- **Purpose:** Expands `%` specifiers in unit-related strings for names, paths, env vars, credentials, etc.
- **Important symbols/config:** `unit_name_printf()`, `unit_full_printf_full()`, specifier handlers (`%n/%N/%p/%i/%j/%f/...`), deprecated cgroup specifier warnings (`%c/%r/%R`).
- **Dependencies:** Generic specifier engine, unit-name escaping/unescaping, manager prefix directories, user/home/shell helpers, `sd-path`.
- **Integration role:** Central formatting layer used by many unit settings that accept specifiers.
- **Risks:** Context-dependent specifiers can be unsafe if introduced for values that depend on yet-to-be-resolved unit settings; length limits vary by API.
- **Study notes:** Distinguish escaped vs unescaped variants (`%i` vs `%I`, `%p` vs `%P`) to avoid path/name bugs.

## FILE: `sources/base-system/systemd/src/core/unit-printf.h`
- **Purpose:** Declares specialized printf-style expansion APIs with different output length ceilings.
- **Important symbols/config:** `unit_name_printf`, `unit_full_printf_full`, and constrained wrappers (`unit_path_printf`, `unit_fd_printf`, `unit_cred_printf`, `unit_env_printf`).
- **Dependencies:** Core unit type.
- **Integration role:** Gives callers explicit APIs matching destination constraints (path/fd/env/credential names).
- **Risks:** Choosing wrong wrapper can truncate or reject expansions.
- **Study notes:** Prefer specific wrapper over generic full formatter for correctness-by-construction.

## FILE: `sources/base-system/systemd/src/core/unit-serialize.c`
- **Purpose:** Serializes/deserializes runtime unit state across daemon reload/reexec and provides deep debug dump output.
- **Important symbols/config:** `unit_serialize_state()`, `unit_deserialize_state()`, marker serialization, embedded job subsection handling, `unit_deserialize_state_skip()`, `unit_dump()`.
- **Dependencies:** Job serialization, cgroup runtime serialization, timestamp/ratelimit parsers, unit-type-specific deserialize hooks via vtable.
- **Integration role:** Persistence boundary for in-memory state continuity and observability tooling.
- **Risks:** Backward/forward compatibility of keys, nested `job` subsection parsing correctness, partial parse tolerance may hide state loss.
- **Study notes:** The deserialize loop is intentionally permissive; unknown keys are logged and ignored to support evolution.

## FILE: `sources/base-system/systemd/src/core/unit-serialize.h`
- **Purpose:** Header for unit state persistence and dump APIs.
- **Important symbols/config:** `unit_serialize_state`, `unit_deserialize_state`, `unit_deserialize_state_skip`, `unit_dump`.
- **Dependencies:** Core forward types and FD set plumbing.
- **Integration role:** Common interface used by manager reload/reexec paths and debugging commands.
- **Risks:** Callers must pass correct `switching_root` semantics to avoid restoring invalid path-based state.
- **Study notes:** Pair with per-unit vtable `serialize`/`deserialize_item` implementations when tracing state recovery.

