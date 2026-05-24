# Research: sources/gaming/wine/dlls/kernel32/toolhelp.c

Source group: `group-018946-0398675a8944`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/kernel32/process.c`
- **Purpose:** Implements core process-related `kernel32` APIs (process creation helpers, process info, affinity/working set/DEP queries, activation context ANSI wrappers, processor-group queries).
- **Important symbols/config:** `wait_input_idle` callback hook (`RegisterWaitForInputIdle`), `system_info` global, legacy PDB32 flag constants, `user_shared_data` at `0x7ffe0000` for DEP policy reads.
- **Key dependencies:** Heavy use of NT layer (`NtQueryInformationProcess`, `NtSetInformationProcess`, `NtQuerySystemInformation`, `RtlExitUserProcess`), plus `CreateProcessA`, heap APIs, and `GetLogicalProcessorInformationEx`.
- **Integration role:** Compatibility bridge between Win32-facing `kernel32` exports and NT/Wine internals; many A->W adapters and legacy APIs (`WinExec`, `LoadModule`) flow through modern process creation.
- **Risks/gaps:** Many APIs are stubs (`UMS`, NUMA parts, firmware env vars, app recovery). `GetProcessDEPPolicy()` queries current process regardless of input handle. Some compatibility behavior is “faked success” (`RegisterApplicationRestart`, `RegisterApplicationRecoveryCallback`).
- **Study notes:** Track which exports are full implementations vs stubs before debugging app behavior; check FIXME paths first for failures in edge APIs.

## FILE: `sources/gaming/wine/dlls/kernel32/profile.c`
- **Purpose:** Full INI/profile subsystem (`Get/WritePrivateProfile*`, section/key enumeration, profile struct read/write), including disk persistence and registry mapping.
- **Important symbols/config:** In-memory tree (`PROFILESECTION`/`PROFILEKEY`), `PROFILE` cache with `N_CACHED_PROFILES=10`, encoding enum (`ANSI/UTF8/UTF16LE/UTF16BE`), global `PROFILE_CritSect`.
- **Key dependencies:** File I/O (`CreateFileW`, `ReadFile`, `WriteFile`), text conversion (`MultiByteToWideChar`, `WideCharToMultiByte`), registry APIs for `IniFileMapping` (`HKLM\...\IniFileMapping`).
- **Integration role:** Implements Windows-compatible INI semantics with mixed storage backends (file + mapped registry), and A/W thunk layers used by legacy apps.
- **Risks/gaps:** Behavior is subtle and compatibility-driven (buffer truncation rules, duplicate keys, mapping modifiers `!#@` mostly ignored). Cache freshness relies on timestamp heuristics (`is_not_current` ~2.1s FAT safety window).
- **Study notes:** For profile bugs, first determine whether call path is mapped-to-registry or raw INI; that branch changes read/write/delete semantics significantly.

## FILE: `sources/gaming/wine/dlls/kernel32/resource.c`
- **Purpose:** Resource lookup wrappers (`FindResource*`, `EnumResource*`) and full resource update pipeline (`Begin/Update/EndUpdateResource*`) for PE files.
- **Important symbols/config:** `QUEUEDUPDATES` tree (`type -> name -> language/data`), `resource_dir_entry`, `resource_data`, resource-size planner (`resource_size_info`).
- **Key dependencies:** PE parsing (`IMAGE_NT_HEADERS`, section tables), file mapping APIs, `wine/list` intrusive lists, NT path/resource conventions.
- **Integration role:** Collects queued resource mutations, optionally merges existing `.rsrc`, then rewrites PE resource directory/data and updates PE headers/data directories.
- **Risks/gaps:** Explicit FIXME: assumes resources are in `.rsrc` and effectively handles best when `.rsrc` is last; section relocation logic is complex and high-risk for malformed/edge PE layouts.
- **Study notes:** Focus on `write_raw_resources()` for correctness issues; it drives resizing, relocation, RVA shifts, and header rewrites.

## FILE: `sources/gaming/wine/dlls/kernel32/sync.c`
- **Purpose:** Synchronization/time/object wrapper layer: mutex/semaphore/timer/job/mapping/named-pipe/mailslot helpers and various ANSI entrypoints.
- **Important symbols/config:** `user_shared_data` tick source, object attribute builders (`get_create_object_attributes`, `get_open_object_attributes`), multimedia timer constants (`MMSYSTIME_*`), i386 `Interlocked*` asm.
- **Key dependencies:** NT syscalls (`NtCreateJobObject`, `NtFsControlFile`, `NtCreateMailslotFile`, `NtQueryInformationFile`, etc.), `Rtl*` wait/completion helpers, charset conversion.
- **Integration role:** Canonical `kernel32` façade that normalizes A/W inputs and delegates to NT primitives.
- **Risks/gaps:** Some APIs are semi-stub/approximate (`GetNamedPipeHandleStateA` warning, session-id getters fixed to current session, `timeBeginPeriod/timeEndPeriod` minimal behavior). Tick count ignores multiplier.
- **Study notes:** Debug by grouping: many failures are parameter-conversion/name-resolution before NT call, not the NT primitive itself.

## FILE: `sources/gaming/wine/dlls/kernel32/tape.c`
- **Purpose:** Tape device and backup API surface.
- **Important symbols/config:** `set_error_from_status()` centralizes `NTSTATUS -> Win32` error mapping and `SetLastError`.
- **Key dependencies:** Tape IOCTLs via `NtDeviceIoControlFile`, tape structs from `ntddtape.h`.
- **Integration role:** Thin wrappers over kernel tape controls (`CreateTapePartition`, `EraseTape`, `Get/SetTape*`, `WriteTapemark`).
- **Risks/gaps:** `BackupRead/BackupSeek/BackupWrite` are unsupported stubs (`ERROR_NOT_SUPPORTED`), so backup-stream consumers may fail.
- **Study notes:** For tape issues, inspect driver/IOCTL support first; this layer mostly forwards with minimal policy.

## FILE: `sources/gaming/wine/dlls/kernel32/thread.c`
- **Purpose:** Core thread bootstrap and identity/affinity helpers.
- **Important symbols/config:** `BaseThreadInitThunk` has arch-specific asm; i386 path intentionally misaligns stack for compatibility (“Doom 3 needs this”).
- **Key dependencies:** `RtlExitUserThread`, `NtQuery/SetInformationThread`, TEB access (`NtCurrentTeb()->ClientId`).
- **Integration role:** Entry trampoline from loader/runtime into user start routine, then controlled thread exit; exposes pseudo-handle/current ID exports.
- **Risks/gaps:** `Wow64GetThreadSelectorEntry` stubbed; selector APIs depend on NT descriptor-query support.
- **Study notes:** Thread-start crashes may be ABI/stack-layout sensitive; inspect arch-specific thunk path first.

## FILE: `sources/gaming/wine/dlls/kernel32/toolhelp.c`
- **Purpose:** Implements Toolhelp snapshots (`CreateToolhelp32Snapshot`, `Process32*`, `Thread32*`, `Module32*`) using captured process/thread/module data.
- **Important symbols/config:** Snapshot shared-memory layout (`struct snapshot` with offsets/counts), module fetch via PEB/LDR walking, WoW64-specific branch logic (`TH32CS_SNAPMODULE32` behavior).
- **Key dependencies:** `NtQuerySystemInformation(SystemProcessInformation)`, `NtQueryInformationProcess`, `ReadProcessMemory`, `IsWow64Process`, file mapping APIs.
- **Integration role:** Provides Win32 snapshot semantics by materializing a static point-in-time dataset into a section object consumed by iterator APIs.
- **Risks/gaps:** Complex WoW64 compatibility paths (including old-WoW64 special cases); enumeration data can be stale immediately after snapshot creation by design.
- **Study notes:** Module-enumeration discrepancies often trace to WoW64 mode/flags and path rewrite logic (`system32` -> `syswow64` for 32-bit module view).

## FILE: `sources/gaming/wine/dlls/kernel32/version.c`
- **Purpose:** Implements `VerifyVersionInfoA/W` condition-mask evaluation and related version checks.
- **Important symbols/config:** `version_update_condition()` handles chained comparison semantics across major/minor/SP fields; `version_compare_values()` applies `VER_*` operators.
- **Key dependencies:** `GetVersionExW`, bitfield parsing of `dwlConditionMask`.
- **Integration role:** Compatibility-critical gate used by installers/apps to test OS version/suite/product constraints.
- **Risks/gaps:** Terminal Services install-mode APIs are stubs. Version checks inherit behavior limitations of reported version source.
- **Study notes:** Failures usually come from condition-mask composition; inspect field-by-field condition bits (3-bit slots) when reproducing app logic.

## FILE: `sources/gaming/wine/dlls/kernel32/version.rc`
- **Purpose:** Resource script metadata for `kernel32.dll` version info.
- **Important symbols/config:** `VER_FILEDESCRIPTION_STR` = `"Wine kernel DLL"`, `VER_INTERNALNAME_STR` = `"kernel32.dll"`, includes shared template `common.ver`.
- **Key dependencies:** `winresrc.h`, resource build system (`#pragma makedep po`).
- **Integration role:** Supplies standard VERSIONINFO resource fields for binaries/tools that inspect DLL metadata.
- **Risks/gaps:** Low runtime risk; correctness is mostly packaging/metadata consistency.
- **Study notes:** If version resource text differs across modules, check shared `common.ver` expansion path.

## FILE: `sources/gaming/wine/dlls/kernel32/virtual.c`
- **Purpose:** Implements legacy pointer-validation APIs (`IsBad*`) and protected string helpers (`lstrcat/lstrcpy` A/W) with SEH guards.
- **Important symbols/config:** `badptr_handler()` traps access violations/stack overflow and restores guard page on overflow; uses global `system_info.PageSize`.
- **Key dependencies:** SEH macros (`__TRY/__EXCEPT`), NT virtual memory protect call for guard restoration, CRT string ops.
- **Integration role:** Maintains Win32-compatible behavior for old APIs that probe caller memory and tolerate faults.
- **Risks/gaps:** `IsBadWritePtr` mutates probed memory (`|=0`) by design; these APIs are inherently racy/deprecated and can still produce side effects.
- **Study notes:** Treat this as compatibility code, not safety primitives; modern callers should avoid relying on `IsBad*` semantics.

## FILE: `sources/gaming/wine/dlls/kernel32/volume.c`
- **Purpose:** Volume/drive helpers including label setting, DOS device/path conversions, volume enumeration wrappers, and mount-point operations.
- **Important symbols/config:** Filesystem probes (`FS_FAT*`, `FS_ISO9660`, `FS_UDF`), low-level superblock parsing constants (`BLOCK_SIZE`, offsets), `.windows-label` fallback file behavior.
- **Key dependencies:** Device/file I/O, NT path conversion (`RtlDosPathNameToNtPathName_U_WithStatus`), reparse-point FSCTL (`FSCTL_SET_REPARSE_POINT`), ANSI/Wide path conversion helpers.
- **Integration role:** Bridges Windows volume management semantics onto Wine/host filesystem features, with partial emulation where direct FS support is absent.
- **Risks/gaps:** Several mount-point enumeration/deletion APIs are stubs; label-setting behavior is partly synthetic (fallback file) and may diverge from native Windows.
- **Study notes:** For label/mount issues, distinguish real device-path path (direct IOCTL/sector reads) from fallback file-based emulation path.

