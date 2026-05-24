# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/environ.go

Source group: `group-028988-c470178559e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/args.go`
- **Purpose:** Implements WASI `args_get` and `args_sizes_get` to expose argv data from host `Sys` context into guest memory.
- **Important symbols/config:**
  - `argsGet`, `argsGetFn`
  - `argsSizesGet`, `argsSizesGetFn`
  - Uses shared helper `writeOffsetsAndNullTerminatedValues(...)`.
- **Dependencies:**
  - `api.Module`/`api.Memory` for guest memory I/O.
  - `wasm.ModuleInstance.Sys` for `Args()` and `ArgsSize()`.
  - `wasip1` for exported names.
- **Integration role:** Core WASI process bootstrap path; many libc startup paths call `args_sizes_get` then `args_get`.
- **Risks/quirks:**
  - Memory write failures map to `EFAULT` (correct for WASI), but caller must size buffers correctly.
  - Hard cast to `*wasm.ModuleInstance`; assumes wazero internal module type.
- **Study notes:** Pair with `wasi.go` helper to understand exact in-memory layout and NUL termination behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/clock.go`
- **Purpose:** Implements WASI `clock_res_get` and `clock_time_get`.
- **Important symbols/config:**
  - `clockResGetFn`: supports only `ClockIDRealtime` and `ClockIDMonotonic`.
  - `clockTimeGetFn`: same clock IDs; ignores `precision` (`TODO` noted).
- **Dependencies:**
  - `Sys` time providers: `WalltimeResolution`, `NanotimeResolution`, `WalltimeNanos`, `Nanotime`.
  - `api.Memory` writes (`WriteUint64Le`).
- **Integration role:** Used by runtimes/libc for time queries and sleep/poll logic.
- **Risks/quirks:**
  - Unsupported/invalid clock IDs return `EINVAL` (not `ENOTSUP` despite comments listing both).
  - `precision` currently ignored, so behavior may differ from stricter implementations.
- **Study notes:** Compare with `poll.go` clock-subscription handling for end-to-end timing semantics.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/environ.go`
- **Purpose:** Implements WASI `environ_get` and `environ_sizes_get` for environment variable export.
- **Important symbols/config:**
  - `environGetFn`, `environSizesGetFn`
  - Shared writer: `writeOffsetsAndNullTerminatedValues(...)`.
- **Dependencies:**
  - `Sys.Environ()` and `Sys.EnvironSize()`.
  - Guest memory read/write helpers.
- **Integration role:** Process initialization path alongside args functions.
- **Risks/quirks:**
  - Correctly handles non-contiguous result offsets by independent writes.
  - Returns `EFAULT` on any out-of-range memory access.
- **Study notes:** Same data-shaping pattern as `args.go`; these two are good to review together.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/fs.go`
- **Purpose:** Main WASI filesystem implementation: fd ops, path ops, stat/metadata, directory read, open/seek/read/write, link/symlink/rename/unlink, and related helpers.
- **Important symbols/config:**
  - FD ops: `fdClose`, `fdRead`, `fdWrite`, `fdSeek`, `fdTell`, `fdReaddir`, `fdFilestatGet/Set*`, `fdFdstatGet/SetFlags`, `fdRenumber`, `fdSync`, `fdDatasync`, `fdAllocate`, `fdAdvise`.
  - Path ops: `pathOpen`, `pathCreateDirectory`, `pathFilestatGet/SetTimes`, `pathReadlink`, `pathRename`, `pathLink`, `pathSymlink`, `pathRemoveDirectory`, `pathUnlinkFile`.
  - Helpers: `atPath`, `preopenPath`, `openFlags`, `readv`, `writev`, `direntCache`, `maxDirents`, `writeDirents`, `toTimes`.
  - Rights constants retained: `fileRightsBase`, `dirRightsBase` (compat metadata; rights model removed in WASI).
- **Dependencies:**
  - `internal/sys.FSContext` for FD table and open/close/renumber logic.
  - `experimental/sys` file/FS interfaces and errno values.
  - `internal/sock` type assertions for socket filetype tagging.
  - `api.Memory` for iovec/struct marshalling.
- **Integration role:** Largest integration surface with host filesystem; central to WASI libc compatibility and test-suite behavior.
- **Risks/quirks:**
  - **Capability divergence:** `openFlags` comments explicitly note behavior differences vs runtimes enforcing stricter WASI rights semantics.
  - **Cross-filesystem ops:** `pathLink`/`pathRename` return `ENOSYS` when source/dest FS differ.
  - **Directory behavior edge-cases:** `fdSeek` rejects directories (`EISDIR`) to satisfy tests even if POSIX may differ.
  - **Potential panic path:** `maxDirents` panics on absurdly large filename lengths (defensive overflow guard).
  - **`unsafe.String` usage:** in `pathSymlinkFn` for old path conversion; efficient but requires careful memory assumptions.
  - **Partial feature/no-op:** `fdAdvise` validates args but is effectively no-op.
- **Study notes:**
  - `atPath` is key security gate: cleans path, enforces `fs.ValidPath`, manages preopen-relative resolution.
  - `readv`/`writev` are shared by file and socket paths; good focal point for data-plane behavior.
  - `fdReaddir` has nuanced truncation logic (`bufused==buf_len` indicates more entries).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/poll.go`
- **Purpose:** Implements WASI `poll_oneoff` for clock and fd readiness subscriptions.
- **Important symbols/config:**
  - `pollOneoffFn`, `processClockEvent`, `writeEvent`.
  - Internal `event` struct carries event type, userdata, errno.
- **Dependencies:**
  - `Sys.FS()` lookup and stdin polling (`File.Poll` with `fsapi.POLLIN`).
  - `Sys.Nanosleep` for clock waits.
  - WASI layout constants (48-byte subscription, 32-byte event).
- **Integration role:** Enables libc sleep and poll-like behavior; critical for async-ish guest logic.
- **Risks/quirks:**
  - Supports only relative clock events; absolute timeout flag returns `ENOTSUP`.
  - `fd_write` subscriptions return `Notsup` even for valid FDs (explicitly limited behavior).
  - Blocking stdin handling is special-cased; semantics may differ from full multi-fd poll implementations.
  - Uses `timeout.Milliseconds()` for stdin poll; sub-millisecond precision is effectively truncated.
- **Study notes:** This is intentionally partial WASI polling; compare supported event types vs spec expectations in guest toolchains.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/proc.go`
- **Purpose:** Process control functions: `proc_exit` implementation and `proc_raise` stub.
- **Important symbols/config:**
  - `procExit` manually defined `wasm.HostFunc` (not via `newHostFunc`) because it doesn’t return errno conventionally; it terminates execution.
  - `procExitFn`: closes module with exit code, then panics `sys.NewExitError(exitCode)`.
  - `procRaise`: `NOSYS` stub.
- **Dependencies:** `api.Module.CloseWithExitCode`, `sys.NewExitError`, WASI export names.
- **Integration role:** Primary termination path for guest programs.
- **Risks/quirks:**
  - Relies on panic-for-control-flow after close; expected in wazero execution model.
  - `proc_raise` permanently unsupported.
- **Study notes:** Important for understanding why execution aborts immediately after guest `exit()`.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/random.go`
- **Purpose:** Implements WASI `random_get`.
- **Important symbols/config:**
  - `randomGetFn` reads writable memory slice then fills via `io.ReadAtLeast(randSource, ...)`.
- **Dependencies:**
  - `Sys.RandSource()` as entropy provider.
  - `api.Memory.Read` for direct mutable slice.
- **Integration role:** Entropy source for libc/random consumers and security-sensitive guest code.
- **Risks/quirks:**
  - Any read failure from host RNG maps to `EIO`.
  - Large `buf_len` depends on memory bounds and source throughput.
- **Study notes:** Straightforward implementation; behavior quality mostly depends on configured `RandSource`.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/sched.go`
- **Purpose:** Implements WASI `sched_yield`.
- **Important symbols/config:** `schedYieldFn` calls `Sys.Osyield()`, returns success.
- **Dependencies:** Host scheduler hook via `Sys` context.
- **Integration role:** Cooperative yielding primitive used by some runtimes/guest libs.
- **Risks/quirks:** Semantics depend entirely on host `Osyield` implementation; no additional checks.
- **Study notes:** Minimal wrapper, low complexity.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/sock.go`
- **Purpose:** WASI socket extensions (`sock_accept`, `sock_recv`, `sock_send`, `sock_shutdown`) for TCP-style descriptors.
- **Important symbols/config:**
  - `sockAcceptFn`: accepts and writes new fd.
  - `sockRecvFn`: supports `RI_RECV_PEEK` and default read path via shared `readv`.
  - `sockSendFn`: sends via shared `writev`, `si_flags` must be zero.
  - `sockShutdownFn`: maps WASI `how` flags to internal shutdown constants.
- **Dependencies:**
  - `FSContext` socket methods (`SockAccept`, fd lookup).
  - Type assertions to `socketapi.TCPConn`.
  - `sysfs.MSG_PEEK` for peek recv.
- **Integration role:** Extends base WASI with networking features used by socket-enabled guests.
- **Risks/quirks:**
  - `sockAcceptFn` does not check `WriteUint32Le` success; could miss `EFAULT` reporting.
  - `sockRecv` WAITALL semantics are simplified (“wait all regardless flag” comment).
  - Limited flag support; unsupported flags return `ENOTSUP`.
- **Study notes:** Reuses fs-layer iovec helpers, so socket and file data paths share marshaling behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/imports/wasi_snapshot_preview1/wasi.go`
- **Purpose:** Module wiring and common infrastructure for all `wasi_snapshot_preview1` host functions.
- **Important symbols/config:**
  - Public API: `ModuleName`, `MustInstantiate`, `Instantiate`, `Builder`, `NewBuilder`, `FunctionExporter`.
  - Export registry: `exportFunctions(...)` (spec-ordered list).
  - Function factory: `newHostFunc(...)`, `wasiFunc.Call(...)`.
  - Shared helpers: `writeOffsetsAndNullTerminatedValues(...)`, `stubFunction(...)`.
  - Global `le` set to `binary.LittleEndian`.
- **Dependencies:**
  - wazero runtime/host module builder APIs.
  - `wasip1` names and errno mapping (`ToErrno`).
  - `api.Memory` and internal host function exporter interface.
- **Integration role:** Entry point used by runtime users to install WASI imports; all per-feature files plug into this exporter.
- **Risks/quirks:**
  - `wasiFunc.Call` maps internal errno to WASI errno; correctness depends on `wasip1.ToErrno`.
  - `stubFunction` hardwires `ErrnoNosys` for removed/unsupported APIs.
- **Study notes:**
  - This file defines the translation contract (Wasm params/results/memory conventions).
  - `writeOffsetsAndNullTerminatedValues` is shared by args/environ and is central for startup ABI correctness.

