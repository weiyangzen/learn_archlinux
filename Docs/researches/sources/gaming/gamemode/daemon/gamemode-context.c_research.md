# Research: sources/gaming/gamemode/daemon/gamemode-context.c

Source group: `group-017840-e60993e8b196`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamemode/daemon/README.md`
- **Purpose**: Operator-facing behavior/feature contract for `gamemoded` CLI and runtime optimizations.
- **Important config/features**: `softrealtime`, `renice`, `ioprio`, GPU optimization flags, script hooks, reaper behavior, scheduler caveats (`SCHED_ISO`, priority inversion), CPU governor prerequisites.
- **Dependencies/integration**: Assumes kernel/scheduler capabilities, PAM limits, sysfs/proc tunables, GPU driver support (`amdgpu`, NVIDIA Coolbits), and manpage/docs.
- **Risks**: User misconfiguration can reduce performance/stability (over-aggressive nice/OC, unsupported governor environments).
- **Study notes**: Treat this as intended semantics baseline; verify implementation parity in `gamemode-config.c`, `gamemode-context.c`, and helper tools in `LIBEXECDIR`.

## `sources/gaming/gamemode/daemon/gamemode-config.c`
- **Purpose**: Central config loader/validator with thread-safe getters and live-reload detection via inotify.
- **Important symbols/config**: `GameModeConfig`, `inih_handler`, `load_config_files`, `config_needs_reload`, `CONFIG_NAME`, defaults (`reaper_frequency=5`, `script_timeout=10`, etc.), protected `[gpu]` handling, whitelist/blacklist and supervisor filters.
- **Dependencies**: `inih` parser, pthread rwlocks, inotify, filesystem paths (`SYSCONFDIR`, `/etc`, `$XDG_CONFIG_HOME`, `$PWD`), shared logging/helper macros.
- **Integration role**: Supplies validated runtime parameters to context, scheduler, CPU/GPU, scripts, and policy checks.
- **Risks**:
  - `[gpu]` “unsafe location” warning does not hard-block assignment in handler (logs but still parses).
  - Filter matching is substring-based (`strstr`), not exact/path-aware.
  - Header comment mismatch: whitelist-empty behavior comment differs from implementation.
- **Study notes**: Review merge precedence and watcher behavior carefully; reload is full reset+reparse, not incremental.

## `sources/gaming/gamemode/daemon/gamemode-config.h`
- **Purpose**: Public config API contract and constants.
- **Important symbols/config**: `CONFIG_LIST_MAX`, `CONFIG_VALUE_MAX`, `IOPRIO_*` special values, config lifecycle (`create/init/reload/destroy`), typed getters.
- **Dependencies**: Consumers in context/optimization modules.
- **Integration role**: Single interface boundary between daemon logic and parsed configuration state.
- **Risks**: Comment for `config_get_client_whitelisted` conflicts with actual implementation semantics.
- **Study notes**: Use this header to map which settings are actually consumed at runtime.

## `sources/gaming/gamemode/daemon/gamemode-context.c`
- **Purpose**: Core state machine managing client registrations and enter/leave transitions for all optimizations.
- **Important symbols/config**: `GameModeContext`, `GameModeClient`, `game_mode_context_register/unregister/query_status/restart`, reaper thread, `game_mode_context_enter/leave`, config reload path, Wine exe resolution hook.
- **Dependencies**: Config module, CPU/GPU/scheduling/ioprio modules, splitlock/profile/governor helpers, external privileged tools (`pkexec` + `LIBEXECDIR/*`), systemd notify.
- **Integration role**: Orchestrator tying DBus requests to optimization application/rollback and lifecycle/refcount semantics.
- **Risks**:
  - Potential locking issues: some flows combine nested/context locks and long external calls while locked.
  - `restart` path uses read lock while performing mutating enter/leave operations.
  - Heavy reliance on external binaries/permissions can partially apply state on failure.
- **Study notes**: This is the primary control-plane file; trace register→enter and unregister→leave for behavior guarantees.

## `sources/gaming/gamemode/daemon/gamemode-cpu.c`
- **Purpose**: CPU core parking/pinning detection and application logic.
- **Important symbols/config**: `GameModeCPUInfo`, `game_mode_initialise_cpu`, `game_mode_park_cpu`, `game_mode_apply_core_pinning`, auto-detection via `/sys/devices/system/cpu/*`, P/E core and cache/frequency heuristics, config keys `park_cores`/`pin_cores`.
- **Dependencies**: Linux cpuset APIs (`CPU_ALLOC*`, `sched_setaffinity`), sysfs topology/freq files, privileged `cpucorectl`.
- **Integration role**: Supplies per-client affinity and system-wide core offline/online actions during context transitions.
- **Risks**:
  - Heuristics may misclassify heterogeneous systems.
  - Affinity changes iterate thread directories; races with thread churn are expected.
- **Study notes**: Understand two modes clearly: pinning (per-process affinity) vs parking (global CPU offline/online).

## `sources/gaming/gamemode/daemon/gamemode-dbus.c`
- **Purpose**: DBus service surface for registering/unregistering/querying/restarting and listing active games.
- **Important symbols/config**: `gamemode_vtable`, game object fallback vtable, methods `RegisterGame*`, `QueryStatus*`, `RefreshConfig`, `ListGames`, signals `GameRegistered`/`GameUnregistered`, `ClientCount` property.
- **Dependencies**: `sd-bus`/`elogind` APIs, context APIs, pidfd helper conversion.
- **Integration role**: IPC entrypoint; all external clients interact through this layer.
- **Risks**:
  - Trust model depends on method variant; plain PID methods can be abused if caller identity is not strongly bound externally.
  - Dynamic object enumeration/lookup must stay consistent with concurrent client list mutation.
- **Study notes**: Compare PID vs PIDFD methods for stronger identity semantics.

## `sources/gaming/gamemode/daemon/gamemode-gpu.c`
- **Purpose**: GPU optimization config init/apply/readback wrapper.
- **Important symbols/config**: `game_mode_initialise_gpu`, `game_mode_apply_gpu`, `game_mode_get_gpu`, `apply_gpu_optimisations=accept-responsibility`, NVIDIA clock/powermizer fields, AMD performance level.
- **Dependencies**: `common-gpu` vendor detection, privileged `gpuclockctl` helper.
- **Integration role**: Captures baseline GPU state on enter and restores on leave via context.
- **Risks**:
  - Strong dependence on external tool output format.
  - Hard safety caps are heuristic and compile-time, not hardware-aware.
- **Study notes**: Behavior differs materially by vendor; NVIDIA path includes more tunables and parsing surface.

## `sources/gaming/gamemode/daemon/gamemode-ioprio.c`
- **Purpose**: Per-thread I/O priority apply/restore for client processes.
- **Important symbols/config**: Linux `ioprio_get/set` syscall wrappers, `game_mode_apply_ioprio`, `IOPRIO_CLASS_BE`, config-derived value handling.
- **Dependencies**: `/proc/<pid>/task`, syscall availability, config `ioprio`.
- **Integration role**: Called on client register/unregister to optimize disk I/O responsiveness.
- **Risks**:
  - Thread churn races are tolerated but noisy.
  - Only BE class supported; no RT class escalation path.
- **Study notes**: “expected value” guard avoids stomping externally modified priorities, which trades robustness for non-interference.

## `sources/gaming/gamemode/daemon/gamemode-sched.c`
- **Purpose**: CPU scheduler and nice adjustments for game processes.
- **Important symbols/config**: `game_mode_apply_renice`, `game_mode_apply_scheduling`, `SCHED_ISO` fallback define, `softrealtime` (`on/off/auto`), `renice` range enforcement handled in config.
- **Dependencies**: `setpriority/getpriority`, `sched_setscheduler`, kernel support for `SCHED_ISO`.
- **Integration role**: Applied per client during registration; reverted on unregistration.
- **Risks**:
  - Kernel/permission incompatibilities common; behavior degrades to logged failures.
  - Auto softrealtime heuristic (`get_nprocs()>3`) may not match real workload characteristics.
- **Study notes**: Read logs/hints here to diagnose common “feature didn’t apply” user reports.

## `sources/gaming/gamemode/daemon/gamemode-tests.c`
- **Purpose**: Runtime integration test harness executed via `gamemoded -t`.
- **Important symbols/config**: `game_mode_run_client_tests`, basic/dual/reaper/supervisor tests, feature tests (governor/profile/scripts/gpu/renice/ioprio/x3d), multithreaded process-tree checks.
- **Dependencies**: DBus client library (`gamemode_client.h`), helper binaries (`gamemoderun`, `x3dmodectl`), live daemon state, process control primitives.
- **Integration role**: Validates end-to-end behavior rather than unit-level logic.
- **Risks**:
  - Environment-sensitive and privilege-sensitive; many optional/skip paths.
  - Can be flaky with timing/process cleanup assumptions.
- **Study notes**: Useful map of expected semantics and return codes; optional-feature handling is explicit.

## `sources/gaming/gamemode/daemon/gamemode-wine.c`
- **Purpose**: Resolve Wine preloaders/loaders to actual Windows-target executable path for filtering/attribution.
- **Important symbols/config**: `game_mode_resolve_wine_preloader`, procfd-based `/proc` reads, `cmdline` parsing, `WINEPREFIX`/HOME fallback, DOS-to-Unix path translation.
- **Dependencies**: `/proc/<pid>` stability, environment access, filesystem resolution (`realpath`).
- **Integration role**: Improves whitelist/blacklist matching and logging correctness for Wine-launched games.
- **Risks**:
  - Heuristic parsing may fail with unusual Wine launch patterns.
  - Depends on process still being alive and readable.
- **Study notes**: Good example of race-resistant `/proc` handling via directory FD + `openat`.

## `sources/gaming/gamemode/daemon/gamemode.h`
- **Purpose**: Internal daemon-wide API header connecting modules.
- **Important symbols/config**: Opaque types, context lifecycle/operations, client accessors, CPU/GPU/sched/ioprio/Wine/test/dbus function declarations.
- **Dependencies**: Included by almost all daemon source files.
- **Integration role**: Defines module boundaries and cross-file contracts.
- **Risks**: Minor type inconsistency (`u_int64_t` vs `uint64_t` style elsewhere) can reduce portability clarity.
- **Study notes**: Start here when building call graph across daemon modules.

## `sources/gaming/gamemode/daemon/gamemoded.c`
- **Purpose**: Executable entrypoint: CLI mode handling, daemon bootstrap, signal handling, and DBus loop startup.
- **Important symbols/config**: `main`, `daemonize`, signal handlers, options (`-r/-s/-R/-t/-d/-l/-v/-h`), context init/destroy, syslog enable, status/request/test paths.
- **Dependencies**: `gamemode_client` API for CLI request/status, context/dbus modules for daemon mode, systemd notify.
- **Integration role**: Multiplexes “client command tool” and long-lived daemon behavior in one binary.
- **Risks**:
  - CLI request/status flows depend on daemon availability and DBus correctness.
  - Daemonization and fd redirection are classic operational failure points.
- **Study notes**: Useful for understanding user-facing return-code semantics and startup sequence.

## `sources/gaming/gamemode/daemon/meson.build`
- **Purpose**: Build definition for daemon target and a compile-smoke test.
- **Important symbols/config**: `daemon_sources`, `gamemoded` executable target, dependencies (`sd_bus_dep`, `inih_dependency`, threads, common daemon lib), validation test (`gamemoded -v`).
- **Dependencies**: Meson/Ninja toolchain; external libs configured in parent build files.
- **Integration role**: Declares the daemon composition and links all runtime modules.
- **Risks**: Smoke test only verifies binary startup/version path, not runtime capabilities.
- **Study notes**: `daemon_sources` list is authoritative for module inclusion/order in this component.

