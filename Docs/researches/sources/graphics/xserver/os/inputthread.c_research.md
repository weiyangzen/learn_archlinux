# Research: sources/graphics/xserver/os/inputthread.c

Source group: `group-022513-0a3aa0504fee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/os/.gitignore`
- Purpose: Ignores local build artifact `os.O` in this directory.
- Important symbols/configuration: Single pattern `os.O`; no wildcard scope beyond exact filename.
- Dependencies: Git ignore behavior only.
- Integration role: Keeps generated object output from polluting source diffs.
- Risks: If build output naming changes, stale artifacts may no longer be ignored.
- Study notes: Check top-level ignore rules to confirm whether other `os/*.o` artifacts are handled elsewhere.

## `sources/graphics/xserver/os/WaitFor.c`
- Purpose: Main wait/scheduling loop (`WaitForSomething`) plus generic timer framework and screensaver/DPMS timeout handling.
- Important symbols/configuration: `WaitForSomething`, `TimerSet/Force/Cancel/Free/Check/Init`, `ScreenSaverTimeoutExpire`, `SetScreenSaverTimer`, `timers` list, `SmartScheduleStartTimer/StopTimer`, `DPMSExtension` and `BUSFAULT` conditionals.
- Dependencies: `ospoll_wait`, client readiness helpers, work queue, block/wakeup handlers, input-thread lock (`input_lock`), DPMS/saver globals, `busfault_check`.
- Integration role: Central scheduler boundary between client I/O readiness, timed work, and server idle/power behavior.
- Risks: Time-rewind recovery is complex (`CheckAllTimers` restart logic); timer callback reentrancy can mutate timer list; polling/error paths must preserve fairness and avoid spin.
- Study notes: Trace call graph from `Dispatch()` into `WaitForSomething`; compare timer usage sites to validate assumptions about callback lifetime and lock discipline.

## `sources/graphics/xserver/os/access.c`
- Purpose: Access-control engine for host-based and server-interpreted authorization (`xhost`-style logic).
- Important symbols/configuration: `HOST` list (`selfhosts`, `validhosts`), `AccessEnabled`, `LocalHostEnabled`, `LocalAccessScope`, `AddHost/RemoveHost/GetHosts/InvalidHost`, SI type registry (`siTypeAdd`, `siAddrMatch`, `siCheckAddr`), local credential types (`localuser`, `localgroup`).
- Dependencies: Xtrans peer address APIs, network interface discovery (`getifaddrs`/`ioctl` branches), XACE hooks, libc resolver (`getaddrinfo`), OS credential syscalls (`getpeerucred`/`SO_PEERCRED`/`getpeereid`).
- Integration role: Fallback authorization path when protocol auth fails; also controls who may mutate server access lists.
- Risks: Heavy platform-conditional code paths are easy to regress; hostname SI entries resolve at check time (DNS behavior can change dynamically); credential availability differs by OS, weakening localuser/localgroup semantics on unsupported platforms.
- Study notes: Focus on `InvalidHost` + `ClientAuthorized` interaction in `connection.c`; verify which SI types are enabled on your target build flags.

## `sources/graphics/xserver/os/auth.c`
- Purpose: Authorization protocol dispatcher and auth-file loader/reloader.
- Important symbols/configuration: `protocols[]` registry (`MIT-MAGIC-COOKIE-1`, optional `XDM-AUTHORIZATION-1`), `InitAuthorization`, `LoadAuthorization`, `CheckAuthorization`, `ResetAuthorization`, `GenerateRandomData`.
- Dependencies: `XauReadAuth`, per-protocol handlers (`Mit*`, `Xdm*`), filesystem stat/mtime, local access toggles (`EnableLocalAccess`/`DisableLocalAccess`).
- Integration role: Primary protocol-level client authentication gate before host ACL fallback.
- Risks: Reload behavior depends on mtime/stat; repeated reloads append via protocol `Add` handlers unless reset logic elsewhere clears state; auth file read failure handling intentionally preserves prior loaded state, which can surprise operators.
- Study notes: Pair this with `mitauth.c` and `connection.c::ClientAuthorized`; inspect server reset flow to confirm when `ResetAuthorization()` is invoked.

## `sources/graphics/xserver/os/backtrace.c`
- Purpose: Portable stack trace emission for fatal/error diagnostics with multiple platform backends.
- Important symbols/configuration: `xorg_backtrace`, libunwind path (`HAVE_LIBUNWIND`), glibc `backtrace`, Solaris `walkcontext`/`pstack` fallbacks.
- Dependencies: `libunwind`, `dladdr`, `execinfo`, OS-specific context/signal APIs.
- Integration role: Used by crash/fatal handling to produce actionable call stacks in logs.
- Risks: Capability and output fidelity vary widely by compile/runtime environment; signal-context safety is partial and backend-dependent.
- Study notes: Confirm which backend your build selects; test with symbols/stripped binaries to evaluate real diagnostic value.

## `sources/graphics/xserver/os/busfault.c`
- Purpose: Recover from `SIGBUS` caused by truncated mmapped shared files by remapping faulted pages to anonymous memory.
- Important symbols/configuration: `busfault_register_mmap`, `busfault_unregister`, `busfault_check`, `busfault_init`, `busfault_sigaction`, `busfaulted` flag/list.
- Dependencies: `sigaction(SIGBUS)`, `mmap(MAP_ANON|MAP_PRIVATE|MAP_FIXED)`, xorg list helpers.
- Integration role: Defensive runtime safety layer for shared-memory-backed resources used by clients.
- Risks: Signal handler path is fragile; if fault not recognized or remap fails it escalates to previous handler/FatalError; correctness depends on registered region bookkeeping.
- Study notes: Find all `busfault_register_mmap` callsites to understand what resources can trigger this path and how `notify` callbacks repair higher-level state.

## `sources/graphics/xserver/os/busfault.h`
- Purpose: Public interface for optional busfault recovery subsystem.
- Important symbols/configuration: `BUSFAULT` compile gate; API declarations and `busfault_notify_ptr`.
- Dependencies: `dix-config.h`, `misc.h`, system `size_t`.
- Integration role: Lets other OS/DDX code register vulnerable mmap ranges without exposing implementation details.
- Risks: If `BUSFAULT` is disabled, callers must be conditionally compiled or provide alternate behavior.
- Study notes: Check Meson `BUSFAULT` option and target platform support before relying on this API.

## `sources/graphics/xserver/os/client.c`
- Purpose: Collect and cache per-client identity metadata (PID, executable name, args).
- Important symbols/configuration: `DetermineClientPid`, `DetermineClientCmd`, `ReserveClientIds`, `ReleaseClientIds`, `GetClientPid/CmdName/CmdArgs`; active only with `CLIENTIDS`.
- Dependencies: `GetLocalClientCreds` from access layer, OS-specific proc/sysctl/kvm interfaces.
- Integration role: Feeds observability and extensions (notably XRes) with client attribution data.
- Risks: PID-to-command mapping is platform-specific and racy (PID reuse, proc visibility); command argument parsing differs per OS and may truncate/omit data.
- Study notes: Validate behavior on your deployment OS; ensure lifecycle hooks (`ClientStateInitial/Gone`) are aligned with when consumers query IDs.

## `sources/graphics/xserver/os/connection.c`
- Purpose: Listener setup, accept path, client connection lifecycle, FD notification plumbing, and server-grab client gating.
- Important symbols/configuration: `CreateWellKnownSockets`, `EstablishNewConnections`, `ClientAuthorized`, `CloseDownConnection`, `SetNotifyFd`, `OnlyListenToOneClient/ListenToAllClients`, `ListenOnOpenFD`.
- Dependencies: Xtrans transport layer, `ospoll`, access/auth modules, XACE hooks, optional XDMCP/systemd integration.
- Integration role: Core networking/control-plane entrypoint connecting transport sockets to `ClientPtr` and dispatch machinery.
- Risks: State transitions across poll masks, grab mode, and disconnect paths are subtle; timeout-based pre-auth cleanup can drop slow/stalled clients; listener reset/remap logic must track FD churn correctly.
- Study notes: Follow one full path: listener ready -> accept -> `AllocNewConnection` -> auth -> I/O setup; then shutdown/reset path to confirm symmetry.

## `sources/graphics/xserver/os/inputthread.c`
- Purpose: Optional dedicated thread for input-device polling and event generation.
- Important symbols/configuration: `INPUTTHREAD` compile switch, `InputThreadPreInit/Init/Fini`, `InputThreadRegisterDev/UnregisterDev`, `input_lock/unlock`, hotplug/control pipes.
- Dependencies: pthreads, `ospoll`, device read callbacks (`NotifyFdProcPtr`), DDX hook `ddxInputThreadInit`.
- Integration role: Decouples input readiness handling from main dispatch loop for responsiveness under client load.
- Risks: Concurrency hazards (lock ordering/reentrancy), pipe-based wakeup backpressure, and shutdown ordering (`input_force_unlock` + join) can be fragile.
- Study notes: Audit callers of `input_lock` and timer/list code that shares this lock (notably `WaitFor.c`) to detect deadlock or starvation risks.

## `sources/graphics/xserver/os/io.c`
- Purpose: Client protocol I/O engine: request assembly/parsing, output buffering/flush, and ancillary FD passing.
- Important symbols/configuration: `ReadRequestFromClient`, `WriteToClient`, `FlushClient`, `InsertFakeRequest`, `ResetCurrentRequest`, buffer pools (`FreeInputs/FreeOutputs`), big-request handling.
- Dependencies: Xtrans read/write/readv/sendfd/recvfd, scheduler readiness flags, output-pending client lists, callbacks (`ReplyCallback`, `FlushCallback`).
- Integration role: Data-plane core between transport sockets and protocol dispatcher/reply path.
- Risks: Complex buffer pointer arithmetic and big-request transformations are error-prone; large requests can trigger realloc growth; partial write handling must avoid data corruption and starvation.
- Study notes: Step through `ReadRequestFromClient` with normal and big-request packets; then trace `WriteToClient` + `FlushClient` under EAGAIN behavior.

## `sources/graphics/xserver/os/log.c`
- Purpose: Logging, audit, and fatal-error output subsystem with signal-safe fallback paths.
- Important symbols/configuration: `LogInit/LogClose`, verbosity parameters, `LogMessage*` families, `vpnprintf` sig-safe formatter, `AuditF/VAuditF` dedup timer, `FatalError`.
- Dependencies: stdio/write/fsync, timer API (`TimerSet/Force/Free`), server shutdown hooks (`AbortServer` path).
- Integration role: Central diagnostics pipeline used across OS/dix code, including crash contexts.
- Risks: Global mutable logging state without explicit locking; custom formatter supports limited directives and can mis-handle unexpected format usage; log-file rename/init around dynamic display naming is operationally sensitive.
- Study notes: Compare sig-safe vs normal paths (`inSignalContext`) and verify which code paths are used during fatal signals on your platform.

## `sources/graphics/xserver/os/meson.build`
- Purpose: Build definition for `os` static library sources, feature-gated files, and libc compatibility shims.
- Important symbols/configuration: `srcs_os`, `srcs_libc`, gates for `HAVE_*`, `BUSFAULT`, `xdmcp`, `enable_input_thread`, `xres` (`-DCLIENTIDS`), `libxserver_os`.
- Dependencies: Meson options/config data, pthread/libkvm/system libs, `xau` dependency.
- Integration role: Compile-time composition point determining which runtime subsystems above are present.
- Risks: Feature matrix can silently alter behavior (e.g., no `CLIENTIDS`, no `BUSFAULT`, no input thread); portability fixes depend on accurate `conf_data`.
- Study notes: For any runtime behavior question, start by confirming which Meson options/macros were enabled in the target build.

## `sources/graphics/xserver/os/mitauth.c`
- Purpose: MIT-MAGIC-COOKIE-1 cookie store/check/generation backend.
- Important symbols/configuration: linked-list `mit_auth`, `MitAddCookie`, `MitCheckCookie`, `MitResetCookie`, `MitFromID`, `MitRemoveCookie`, `MitGenerateCookie`.
- Dependencies: `GenerateRandomData` from `auth.c`, `timingsafe_memcmp` for verification.
- Integration role: Default/primary auth protocol implementation used by `auth.c` dispatcher.
- Risks: Linear scans for all operations; mutable global list with no synchronization assumptions; generation returns static buffer pointer (`cookie`) that should be consumed immediately by caller flow.
- Study notes: Cross-check cookie lifecycle with `auth.c::LoadAuthorization` and dynamic auth reload behavior to detect duplicates/stale entries.

