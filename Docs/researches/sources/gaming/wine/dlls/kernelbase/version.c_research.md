# Research: sources/gaming/wine/dlls/kernelbase/version.c

Source group: `group-018966-70f70d6b84a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/kernelbase/sync.c`
- **Purpose:** Implements a large slice of Win32 synchronization/time/IPC APIs in `kernelbase` by translating them to `ntdll` (`Nt*`, `Rtl*`, `DbgUi*`) calls.
- **Important symbols/config:**
  - `user_shared_data` at `0x7ffe0000` for fast tick/interrupt reads (`GetTickCount*`, `QueryInterruptTime*`).
  - `get_nt_timeout()` converts Win32 millisecond timeouts to NT relative 100ns units.
  - `BaseGetNamedObjectDirectory()` caches `\Sessions\<id>\BaseNamedObjects` handle for named kernel objects.
  - `normalize_std_handle()` maps pseudo std handles before waits/registration.
- **Dependencies:** Heavy on NT syscalls (`NtCreate*`, `NtWait*`, `NtQuerySystemInformation`, `NtFsControlFile`), RTL helpers (`RtlWaitOnAddress`, timer queue, condvars, run-once, waits), and mount/debug subsystems (`DbgUi*`).
- **Integration role:** Core compatibility layer for events/mutexes/semaphores/timers/file mappings/IOCP/pipes/waits; many higher-level APIs depend on these wrappers’ status and error mapping behavior.
- **Risks / quirks:**
  - Several **semi-stubs** (`QueryInterruptTimePrecise`, `QueryUnbiasedInterruptTimePrecise`, `SetWaitableTimerEx`, `GetNamedPipeHandleStateW`).
  - `QueryIdleProcessorCycleTime*()` returns `TRUE` unconditionally, even when NT call status may indicate failure.
  - Win9x/NT compatibility branches alter requested access semantics (`is_version_nt()` checks).
  - Complex named-pipe paths and overlapped IO paths are correctness-sensitive.
- **Study notes:** Trace `set_ntstatus()` behavior (error propagation contract), inspect related `kernel32` exports/tests, and compare with Wine tests for waits/pipes/timer queues to spot behavioral deltas.

### `sources/gaming/wine/dlls/kernelbase/thread.c`
- **Purpose:** Implements thread lifecycle/control APIs, TLS/FLS, fibers (including arch-specific context switches), APC queueing, and threadpool wrappers.
- **Important symbols/config:**
  - `_PROC_THREAD_ATTRIBUTE_LIST` parsing in `CreateRemoteThreadEx()` (currently meaningful handling mainly for `PROC_THREAD_ATTRIBUTE_GROUP_AFFINITY`).
  - Fiber core structs: `fiber_data`, `fiber_actctx`; per-arch `switch_fiber` assembly.
  - TLS management uses PEB bitmaps (`TlsBitmap`, `TlsExpansionBitmap`) under `RtlAcquirePebLock()`.
  - Threadpool wrappers map to `Tp*`/`RtlQueueWorkItem`.
- **Dependencies:** `NtCreateThreadEx`, `NtQuery/SetInformationThread`, `RtlCreateUserStack`, `RtlFls*`, activation context APIs, threadpool internals (`TpAlloc*`).
- **Integration role:** Central implementation of process/thread runtime behavior for Wine user-mode apps; fibers and TLS/FLS are foundational for many runtimes.
- **Risks / quirks:**
  - Notable stubs/partials: `QueryThreadCycleTime`, `SetThreadIdealProcessorEx`, `SetThreadUILanguage`, `GetThreadUILanguage` behavior is simplified.
  - `CreateThreadpoolIo()` stores callback via `*(void **)io` relying on ntdll layout convention (ABI-coupling risk).
  - Fiber switch path has a `FIXME` about FP context handling by flags.
- **Study notes:** Validate fiber behavior per architecture and exception/FLS teardown paths; compare with native edge cases around APCs, affinity, and thread info classes.

### `sources/gaming/wine/dlls/kernelbase/version.c`
- **Purpose:** Implements VERSION APIs (`GetFileVersionInfo*`, `VerQueryValue*`, `VerFindFile*`, `GetVersion*`) plus package/version helper parsing.
- **Important symbols/config:**
  - `current_version` + `init_current_version()` implements Windows version reporting policy (manifest compatibility GUID and PE OS version heuristics).
  - `version_data[]` maps compat GUIDs (8.1/10) to reported version tuples.
  - 16-bit/32-bit version resource parsers via `VS_VERSION_INFO_STRUCT16/32` macros and tree traversal helpers.
  - `PackageIdFromFullName()` parses package full-name components and architecture.
- **Dependencies:** PE/NE resource parsing, activation context querying, `RtlImageNtHeader`, file I/O fallback paths, ANSI/Unicode conversions.
- **Integration role:** Determines what applications “see” for OS version and version-resource metadata; directly affects compatibility logic in installers/launchers/apps.
- **Risks / quirks:**
  - Multiple appmodel APIs are stubs returning `APPMODEL_ERROR_NO_PACKAGE`.
  - Buffer-sizing model relies on historical “extra space” conventions (`"FE2X"` marker and doubled-size strategy) for A/W conversions.
  - Legacy NE/PE parsing and language fallback logic are subtle and regression-prone.
- **Study notes:** Prioritize testing around manifest-guid version lies and `VerQueryValueA/W` conversion boundaries; this file strongly influences app compatibility outcomes.

### `sources/gaming/wine/dlls/kernelbase/volume.c`
- **Purpose:** Implements volume/drive/mount-point APIs: volume info, drive type, free space, DOS device mappings, volume enumeration, and mount-manager queries.
- **Important symbols/config:**
  - `read_nt_symlink()`, `open_device_root()`, `query_mount_points()` are core helpers.
  - Uses mount manager IOCTLs (`IOCTL_MOUNTMGR_QUERY_POINTS`, `IOCTL_MOUNTMGR_QUERY_UNIX_DRIVE`) and NT volume/file info classes.
  - `GetVolumePathNameW()` includes symlink/reparse-point walking and DOS-path normalization.
- **Dependencies:** `NtOpenFile`, `NtQueryVolumeInformationFile`, `NtQueryDirectoryObject`, mountmgr device (`MOUNTMGR_DOS_DEVICE_NAME`), path conversion helpers.
- **Integration role:** System storage abstraction layer for apps querying drives, capacities, mount points, and volume GUID names.
- **Risks / quirks:**
  - `DeleteVolumeMountPointW()` is stubbed.
  - `GetVolumeNameForVolumeMountPointW()` explicitly does not support mounted folders beyond simple drive-root style input.
  - Path canonicalization and reparse/symlink handling in `GetVolumePathNameW()` is complex and sensitive to corner cases.
- **Study notes:** Focus on mountmgr interactions and buffer-length behavior (`ERROR_MORE_DATA`, `ERROR_FILENAME_EXCED_RANGE`) since callers depend on exact Windows-compatible semantics.

