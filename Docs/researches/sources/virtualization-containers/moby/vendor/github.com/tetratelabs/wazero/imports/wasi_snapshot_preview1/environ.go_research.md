# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/environ.go

Source group: `group-033993-46f464f2c0e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/args.go`
- **Purpose:** Implements WASI `args_get` and `args_sizes_get` for argv metadata + NUL-terminated argv payload writes into guest memory.
- **Important symbols/config:** `argsGetFn`, `argsSizesGetFn`; relies on `sysCtx.Args()` and `sysCtx.ArgsSize()`; writes `uint32le` offsets/counts and argument blob.
- **Dependencies:** `wasm.ModuleInstance.Sys`, `api.Memory`, shared helper `writeOffsetsAndNullTerminatedValues` (defined in `wasi.go`).
- **Integration role:** Front door for language runtimes expecting POSIX-like `argv`; pairs size call + data call as in WASI contract.
- **Risks:** Strictly memory-bound; returns `EFAULT` on any bounds miss. Correctness depends on caller using prior sizes.
- **Study notes:** Compare with `environ.go` for identical pattern; helper behavior in `wasi.go` is central.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/clock.go`
- **Purpose:** Implements WASI `clock_res_get` and `clock_time_get`.
- **Important symbols/config:** Supports only `ClockIDRealtime` and `ClockIDMonotonic`; `precision` input is currently ignored (`TODO`).
- **Dependencies:** `sysCtx.WalltimeResolution/NanotimeResolution`, `sysCtx.WalltimeNanos/Nanotime`, guest memory uint64 writes.
- **Integration role:** Provides timing primitives used by sleep/time APIs in guest libc/runtime.
- **Risks:** Unsupported/unknown IDs return `EINVAL`; no `ENOTSUP` branching despite docs mention; precision semantics not honored.
- **Study notes:** Validate how upstream callers tolerate ignored precision.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/environ.go`
- **Purpose:** Implements WASI `environ_get` and `environ_sizes_get` for environment key/value export.
- **Important symbols/config:** `environGetFn`, `environSizesGetFn`; sources are `sysCtx.Environ()` and `sysCtx.EnvironSize()`.
- **Dependencies:** Same memory encoding path as args via `writeOffsetsAndNullTerminatedValues`.
- **Integration role:** Supplies process environment (`key=value`) expected by libc startup in guest.
- **Risks:** Memory layout must match prior size query; only `EFAULT` surfaced for write issues.
- **Study notes:** Functionally parallel to `args.go`; both are good candidates for shared test vectors.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/fs.go`
- **Purpose:** Core WASI filesystem/syscall surface: fd ops, path ops, metadata, directory iteration, open/rename/link/symlink/unlink, vectored I/O.
- **Important symbols/config:**
  - FD ops: `fdRead/fdWrite`, `fdPread/fdPwrite`, `fdSeek/fdTell`, `fdFilestat*`, `fdFdstat*`, `fdReaddir`, `fdClose`, `fdSync`.
  - Path ops: `pathOpen`, `pathFilestat*`, `pathCreateDirectory`, `pathReadlink`, `pathRename`, `pathLink`, `pathSymlink`, `pathUnlinkFile`, `pathRemoveDirectory`.
  - Helpers: `atPath`, `openFlags`, `readv/writev`, `maxDirents/writeDirents`, `toTimes`, `getWasiFiletype/getExtendedWasiFiletype`.
  - Rights constants retained (`fileRightsBase`, `dirRightsBase`) despite WASI rights removal.
- **Dependencies:** `internal/sys.FSContext`, `experimental/sys` file+errno APIs, `fsapi`/socket type checks, WASI constants from `wasip1`, guest memory read/write.
- **Integration role:** Main compatibility layer translating WASI ABI + capability-like semantics onto Go-host FS abstractions.
- **Risks:**
  - Several deliberate semantic gaps: `fd_advise` no-op, cross-filesystem `link/rename` => `ENOSYS`, partial rights emulation in `openFlags`.
  - Path security/behavior depends on `path.Clean` + `fs.ValidPath`; returns `EPERM` on escapes/root-invalid forms.
  - `pathSymlinkFn` uses `unsafe.String` from guest memory bytes; correctness assumes non-empty validated buffer.
  - Some operations are behavior-tuned for wasi-testsuite rather than strict POSIX parity.
- **Study notes:** Highest-value file for portability audits; focus on `openFlags`, `atPath`, and directory read truncation logic.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/poll.go`
- **Purpose:** Implements WASI `poll_oneoff` with clock and limited fd event handling.
- **Important symbols/config:** `pollOneoffFn`, `processClockEvent`, `writeEvent`; subscription size assumptions (`48` in, `32` out).
- **Dependencies:** `FSContext` lookup, stdin polling via `File.Poll`, `sysCtx.Nanosleep`, WASI event constants.
- **Integration role:** Enables guest sleep/timeouts and basic readiness polling, especially stdin-driven runtimes.
- **Risks:**
  - Only relative clock events supported; absolute (`subscription_clock_abstime`) returns `ENOTSUP`.
  - `EventTypeFdWrite` currently returns `Notsup` even when fd exists.
  - Timeout path uses `timeout.Milliseconds()` for poll; very large durations may degrade semantics.
- **Study notes:** Good target for feature expansion (full fd readiness and event payload fields beyond minimal errno/type).

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/proc.go`
- **Purpose:** Process-control WASI hooks: `proc_exit` and stubbed `proc_raise`.
- **Important symbols/config:** `procExitFn` closes module with exit code then panics `sys.NewExitError` to force termination flow.
- **Dependencies:** `mod.CloseWithExitCode`, `wazero/sys` exit error type, raw `wasm.HostFunc` construction.
- **Integration role:** Critical termination boundary for guest programs; matches runtime expectations around unreachable code after exit.
- **Risks:** Intentional panic-based control flow must be consistently caught by runtime; `proc_raise` permanently `NOSYS`.
- **Study notes:** Check upstream trap/exit propagation path when integrating with embedding app error handling.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/random.go`
- **Purpose:** Implements WASI `random_get`.
- **Important symbols/config:** Reads writable guest slice and fills via `io.ReadAtLeast(randSource, ..., bufLen)`.
- **Dependencies:** `sysCtx.RandSource()`, guest memory access.
- **Integration role:** Entropy source for guest crypto/session/runtime randomness.
- **Risks:** Any rand source read failure becomes `EIO`; memory bounds failure `EFAULT`.
- **Study notes:** Behavior quality depends entirely on configured `RandSource` in system context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/sched.go`
- **Purpose:** Implements WASI `sched_yield`.
- **Important symbols/config:** `schedYieldFn` delegates to `sysCtx.Osyield()`.
- **Dependencies:** `wasm.ModuleInstance.Sys`.
- **Integration role:** Minimal scheduler hint for cooperative guest workloads.
- **Risks:** Semantics are host-dependent no-op/limited effect depending on `Osyield` implementation.
- **Study notes:** Very thin wrapper; verify in sys context implementation if fairness/latency matters.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/sock.go`
- **Purpose:** Implements WASI socket subset: `sock_accept`, `sock_recv`, `sock_send`, `sock_shutdown`.
- **Important symbols/config:** Restricted to TCP-like interfaces (`socketapi.TCPConn`/accept path in FS context); supports recv flags `PEEK`/`WAITALL` mask checks.
- **Dependencies:** `FSContext` socket-aware methods, `sysfs.MSG_PEEK`, shared `readv/writev` helpers from `fs.go`.
- **Integration role:** Extends filesystem descriptor model to network I/O for WASI apps using socket proposals.
- **Risks:**
  - Type gating is strict (`EBADF` if not TCPConn).
  - Several `mem.Write*` calls ignore boolean return; potential silent memory-write failure behavior.
  - `WAITALL` note says simplified behavior (wait-all regardless flag) for non-peek path.
- **Study notes:** Audit memory-write result handling and recv/send flag fidelity if networking correctness is priority.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/wasi.go`
- **Purpose:** Package entrypoint/composition: module name, builder APIs, export list, generic host func wiring, shared ABI helpers.
- **Important symbols/config:**
  - Public API: `ModuleName`, `MustInstantiate`, `Instantiate`, `NewBuilder`, `NewFunctionExporter`.
  - Export registry: `exportFunctions` defines all WASI exports in spec order.
  - ABI helpers: `newHostFunc`, `wasiFunc.Call` errno mapping, `stubFunction`.
  - Shared data helper: `writeOffsetsAndNullTerminatedValues`.
- **Dependencies:** `wazero` runtime/builder interfaces, `wasm.HostFuncExporter`, `wasip1.ToErrno`.
- **Integration role:** Central bootstrapping layer that binds all per-file syscall handlers into the host module.
- **Risks:** Export completeness/order is manually maintained; missing or incorrect mapping breaks guest imports. Stubbed functions intentionally report `NOSYS`.
- **Study notes:** This file is the best map of feature surface; start here when tracing what WASI calls are actually available.

