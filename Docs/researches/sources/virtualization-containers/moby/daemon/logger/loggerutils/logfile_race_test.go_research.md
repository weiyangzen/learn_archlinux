# Research: sources/virtualization-containers/moby/daemon/logger/loggerutils/logfile_race_test.go

Source group: `group-032621-9e894a1683bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/file_unix.go`
- **Purpose:** Unix implementation of minimal file helpers used by loggerutils (`openFile`, `open`, `unlink`), directly delegating to `os` package behavior.
- **Important symbols/config:** Build tag `//go:build !windows` selects this file on non-Windows platforms.
- **Dependencies:** `os`.
- **Integration role:** Provides platform abstraction used by rotation/compression/tail logic elsewhere (`logfile.go`, `sharedtemp.go`) without platform checks at call sites.
- **Risks:** None beyond standard `os` syscall behavior; no custom semantics like Windows delete-sharing.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/file_windows.go`
- **Purpose:** Windows-specific file primitives to emulate POSIX-like behavior needed by log rotation/follow.
- **Important symbols/config:**  
  - `openFile` uses custom `syscallOpen` with `FILE_SHARE_DELETE`.  
  - `unlink` renames to temp then removes, freeing original name while handles remain open.  
  - `fixLongPath` adds `\\?\` extended path handling for long absolute paths.  
  - Helpers copied/adapted from stdlib (`syscallMode`, `isAbs`, `volumeName`).
- **Dependencies:** `os`, `path/filepath`, `syscall`, `unsafe`.
- **Integration role:** Critical for making rotation/follow/read behavior work on Windows where open handles otherwise block rename/delete.
- **Risks:** Complex platform semantics; path canonicalization intentionally partial (`..` not converted), and custom syscall path may drift from upstream Go behavior.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/file_windows_test.go`
- **Purpose:** Verifies Windows helper semantics around delete/rename with open files and `unlink` behavior.
- **Important symbols/config:** `TestOpenFileDelete`, `TestOpenFileRename`, `TestUnlinkOpenFile`.
- **Dependencies:** `gotest.tools/v3/assert`, standard `io/os/path/filepath/testing`.
- **Integration role:** Guards the Windows contract that enables safe rotation and reopen patterns in `LogFile`.
- **Risks:** OS-timing/filesystem differences can make these tests sensitive on some environments.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/follow.go`
- **Purpose:** Implements follow-mode reader that streams newly written log data, including across rotations.
- **Important symbols/config:**  
  - `follow.Do` main loop: wait for next write pos, flush remaining bytes, reopen on rotation, continue.  
  - `nextPos` coordinates with shared `LogFile.read` state and waiter channel.  
  - `forward` delegates decode/send to `forwarder`.
- **Dependencies:** `context`, `io`, `os`, containerd `log`, local `logger` interfaces, `pkg/errors`.
- **Integration role:** Runtime bridge between writer (`WriteLogEntry`) and consumers (`LogWatcher`) for `Follow=true`.
- **Risks:** Concurrency-sensitive; correctness depends on `fsopMu` and read-state channel discipline to avoid missed/duplicated bytes during rotations.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/log_tag.go`
- **Purpose:** Builds container-aware log tags from config/template.
- **Important symbols/config:**  
  - `DefaultTemplate = "{{.ID}}"`.  
  - Fast-path constants (`ctrShortID`, `imgName`, `hostName`, etc.) avoid template parsing for common tags.  
  - `ParseLogTag` selects `info.Config[logger.AttrLogTag]` over default.
- **Dependencies:** `bytes`, `logger.Info`, `logger/templates`.
- **Integration role:** Shared tag formatting utility for consistent driver metadata.
- **Risks:** Template surface includes exported `logger.Info` fields; undocumented fields may become compatibility debt.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/log_tag_test.go`
- **Purpose:** Table-driven coverage for tag parsing behavior, defaults, overrides, shortcuts, and template-field access.
- **Important symbols/config:** `buildContext` populates realistic `logger.Info`; tests include documented and currently-undocumented placeholders.
- **Dependencies:** `gotest.tools/v3/assert`, `os` (hostname), `logger`.
- **Integration role:** Locks down user-visible tag expansion behavior across changes.
- **Risks:** Hostname-based assertion is environment-dependent; undocumented template support is explicitly noted as potentially unstable.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/logfile.go`
- **Purpose:** Core log file backend: write, rotate, compress, read/tail/follow, and message forwarding with time filtering.
- **Important symbols/config:**  
  - `LogFile` synchronization model: `mu`, `rotateMu`, `fsopMu`, and `read chan logReadState`.  
  - Rotation state `logPos{size,rotation}` with modulo `uint16` sequence.  
  - Config knobs: `capacity`, `maxFiles`, `compress`, `perms`, decoder/tail function injection.  
  - Reader pipeline: `ReadLogs` -> `readLogsLocked` -> `tailFiles` -> optional `follow.Do`.  
  - Compression metadata: gzip header `rotateFileMetadata{LastTime}` used to skip old compressed files for `Since`.
- **Dependencies:** stdlib (`gzip`, `fs`, `sync`, etc.), containerd tracing/log, moby `logger`, pools copy utility, `pkg/errors`.
- **Integration role:** Central implementation for Docker json-file-style file management and stream consumption semantics.
- **Risks:** High concurrency complexity; lock ordering and channel ownership are critical. Async compression plus rotation can create subtle races/regressions if invariants are changed. `forwarder` intentionally drops strict monotonic `since` filtering after first match (correct but non-obvious).

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/logfile_race_test.go`
- **Purpose:** Race-build stress test for concurrent writers across multiple containers/loggers with rotation/compression enabled.
- **Important symbols/config:** `TestConcurrentLogging` with errgroup fan-out, small `capacity` to force rotations.
- **Dependencies:** `errgroup`, moby `logger`/`backend`, `tailfile`, `assert`.
- **Integration role:** Detects data races in hot write/rotate paths under `-race`.
- **Risks:** Does not validate read correctness; primarily race detection, so functional regressions can still pass.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/logfile_test.go`
- **Purpose:** Functional tests for tailing, decode-error handling, rotation behavior, and follow-mode with active readers.
- **Important symbols/config:**  
  - Test decoders (`testDecoder`, `testJSONStreamDecoder`, `dummyDecoder`).  
  - `TestTailFiles` validates tail ordering and corrupted stream skip behavior.  
  - `TestCheckCapacityAndRotate` validates file rollover/compression and recovery from closed file edge case.
- **Dependencies:** `tailfile`, `poll`, `assert/cmp`, standard IO/time/path libs.
- **Integration role:** Main behavioral safety net for `LogFile` end-to-end flow.
- **Risks:** Some checks depend on polling/timeouts; possible flakiness under slow or unusual FS environments.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/queue.go`
- **Purpose:** Bounded message queue wrapper with context-aware enqueue and safe close/drain semantics.
- **Important symbols/config:**  
  - `MessageQueue` fields: `closing`, `closed`, `closeWait`, `cond`, `sendWaiters`, buffered `ch`.  
  - Zero value is usable (`init()` lazily sets internals).  
  - `ErrQueueClosed` sentinel.
- **Dependencies:** `context`, `sync`, moby `logger`, `pkg/errors`.
- **Integration role:** Internal flow-control primitive for logging components that need backpressure and graceful shutdown.
- **Risks:** Concurrency correctness relies on waiter accounting + condition variable; bugs here could panic on close or deadlock blocked senders.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/queue_test.go`
- **Purpose:** Verifies queue enqueue/dequeue behavior, close semantics, cancellation, blocked sender handling, and double-close safety.
- **Important symbols/config:** Single test `TestQueue` covers buffered and unbuffered modes.
- **Dependencies:** `assert`, `context`, `time`, moby `logger`.
- **Integration role:** Protects close/waiter synchronization invariants in `MessageQueue`.
- **Risks:** Timing loop waiting on `sendWaiters` can be sensitive if internals change.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/sharedtemp.go`
- **Purpose:** Deduplicated conversion cache: convert source files to temp-file representations once, share readers across concurrent callers, cleanup by refcount/finalizer.
- **Important symbols/config:**  
  - `sharedTempFileConverter.Do` identifies file identity via `os.SameFile` + `ModTime` guard.  
  - State serialized through `st chan stfcState` (single-owner shared state pattern).  
  - `openNew` / `openExisting` handle in-flight conversion waiters.  
  - `sharedFileReader.Close` decrements refs, closes underlying fd on last ref.
- **Dependencies:** `io`, `os`, `runtime`, `fs`.
- **Integration role:** Used by compressed log readers (`logfile.go`) to avoid repeated decompression work and fd explosion.
- **Risks:** Correctness depends on file identity assumptions and refcount lifecycle; panic on missing map state indicates strict invariant expectations.

## `sources/virtualization-containers/moby/daemon/logger/loggerutils/sharedtemp_test.go`
- **Purpose:** Validates converter behavior for reuse, rename robustness, concurrent requests, error fan-out/retry, and cleanup.
- **Important symbols/config:** Scenarios `OneReaderAtATime`, `RobustToRenames`, `ConcurrentRequests`, `ConvertError`; helper `copyTransform`.
- **Dependencies:** `assert/cmp`, `pkg/errors`, stdlib concurrency/runtime/fs tools.
- **Integration role:** Ensures dedup/defer-cleanup design works under contention and failure.
- **Risks:** Relies on OS delete/dir-listing behavior; includes Windows-specific cleanup caution in comments.

