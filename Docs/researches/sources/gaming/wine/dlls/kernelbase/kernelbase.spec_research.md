# Research: sources/gaming/wine/dlls/kernelbase/kernelbase.spec

Source group: `group-018962-18621b61d853`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/kernelbase/file.c`

- **Purpose**: Core `kernelbase` implementation of Win32 file/path/time/serial APIs, mostly as thin adapters from Win32 contracts to NT-layer syscalls (`Nt*`, `Rtl*`), including ANSI/Unicode bridging and Win9x/WoW64 compatibility quirks.
- **Important symbols/configuration**:
  - `FIND_FIRST_INFO` + `FIND_FIRST_MAGIC`: stateful directory-enumeration handle object used by `FindFirstFileExW`/`FindNextFileW`/`FindClose`.
  - `windows_dir`, `system_dir`, `get_machine_wow64_dir()`, `redirect_path()`: filesystem redirection and system path selection.
  - `oem_file_apis`, `SetFileApisToANSI/OEM`, `file_name_AtoW()`, `file_name_WtoA()`: global mode-dependent ANSI/OEM conversion path.
  - `set_ntstatus()` usage throughout for NTSTATUS→Win32 error translation.
  - Large API clusters: file create/delete/move/copy, path normalization/search, file metadata/time APIs, overlapped I/O, directory notifications, serial-port control.
- **Dependencies**:
  - Heavy reliance on `ntdll` syscall surface (`NtCreateFile`, `NtQueryInformationFile`, `NtNotifyChangeDirectoryFile`, etc.) and `Rtl*` path/locale/time helpers.
  - Uses Win32 structs/constants from `winbase.h`, `winternl.h`, `fileapi.h`, `winioctl.h`, serial DDK headers, and `shlwapi` path helpers.
  - Internal dependency on `kernelbase.h` globals/helpers (`is_wow64`, `set_ntstatus`, heap macro remaps).
- **Integration role**:
  - Implements many exports declared in `kernelbase.spec`; this file is a major behavioral backbone for Wine’s `kernelbase` parity.
  - Bridges user-mode Win32 expectations to Wine/NT object namespace semantics (`\??\` paths, reparse points, DOS-device handling).
  - Supplies compatibility behavior expected by installers/legacy apps (Win9x checks, specific last-error mapping, special-case device handling).
- **Risks / behavior gaps**:
  - Multiple explicit partial implementations (`FIXME`/stubs): e.g., progress/cancel callbacks in copy APIs, stream APIs, some `GetFileInformationByHandleEx` classes, `QueryIoRingCapabilities`.
  - Hardcoded system paths (`C:\windows`, `system32/syswow64/sysarm32`) can diverge from nonstandard prefix layouts if not normalized elsewhere.
  - Some APIs use fixed buffers (`MAX_PATH`, stack buffers), so long-path edge behavior may differ from modern Windows semantics.
  - Complex lifetime/threading for find handles and overlapped I/O; correctness depends on strict handle discipline and NT async semantics.
- **Study notes**:
  - Read by subsystem: (1) path conversion/search, (2) open/create/delete/move/copy, (3) metadata/time, (4) overlapped I/O, (5) serial comm.
  - Track every `FIXME` as a compatibility debt list.
  - Cross-check semantics with `kernelbase.spec` to identify implemented vs stubbed exports.

## FILE: `sources/gaming/wine/dlls/kernelbase/kernelbase.h`

- **Purpose**: Internal shared header for `kernelbase` implementation units.
- **Important symbols/configuration**:
  - Declares conversion helpers `file_name_AtoW()` / `file_name_WtoA()`.
  - Exposes initialization hooks (`init_global_data`, `init_locale`, `init_console`, etc.).
  - Defines globals `windows_dir[]`, `system_dir[]`, `is_wow64`, and derived constant `is_win64`.
  - Defines inline `set_ntstatus()` for standardized NTSTATUS-to-last-error mapping.
  - Remaps `HeapAlloc/HeapReAlloc/HeapFree` to `Rtl*Heap` functions.
- **Dependencies**:
  - Includes `windef.h`, `winbase.h`; assumes NTSTATUS conversion via `RtlNtStatusToDosError`.
- **Integration role**:
  - Provides common ABI/utilities used across `kernelbase` C files to keep behavior consistent.
- **Risks**:
  - Heap macro remapping can obscure allocator provenance during debugging.
  - Global `is_wow64` state requires consistent initialization ordering.
- **Study notes**:
  - Treat this as the behavioral contract file for internal helpers used by `file.c` and peers.

## FILE: `sources/gaming/wine/dlls/kernelbase/kernelbase.rc`

- **Purpose**: Resource script for `kernelbase` module metadata/resources.
- **Important symbols/configuration**:
  - Includes `kernelbase.rgs` as `WINE_REGISTRY` resource ID `1`.
  - Defines English `STRINGTABLE` entries for language group names (`LGRPID_*` constants).
  - `#pragma makedep po` indicates localization/build dependency behavior.
- **Dependencies**:
  - `winresrc.h`, `winnls.h`, and external resource script `kernelbase.rgs`.
- **Integration role**:
  - Supplies registry/resource payload and localized language-group strings consumed by NLS-related APIs.
- **Risks**:
  - Minimal locale coverage shown here (English table only in this file); broader localization depends on external PO/resource pipeline.
- **Study notes**:
  - Verify `kernelbase.rgs` contents when tracing module registration behavior.

## FILE: `sources/gaming/wine/dlls/kernelbase/kernelbase.spec`

- **Purpose**: Export definition/ABI map for `kernelbase.dll` in Wine.
- **Important symbols/configuration**:
  - Declares calling conventions (`stdcall`, `cdecl`, `varargs`), arch-specific rules, and forwarders to `ntdll` or internal symbols.
  - Marks many APIs as `stub`, indicating unimplemented/placeholder exports.
  - Includes aliases/redirections (e.g., `K32*` aliases, A/W pairs, private/internal entry points).
- **Dependencies**:
  - Tight coupling to implementations in `dlls/kernelbase/*.c` and to forwarded `ntdll` symbols.
  - Build/tooling depends on this file for generated export tables and ABI conformance.
- **Integration role**:
  - Canonical surface contract: what external callers can import, how symbols resolve, and which are intentionally incomplete.
- **Risks**:
  - ABI mismatch risk if implementation signatures/behavior drift from spec entries.
  - Large stub surface implies runtime feature gaps for software expecting full Windows behavior.
  - Forwarder correctness is critical; wrong target or convention can cause hard-to-debug crashes.
- **Study notes**:
  - Use this as the index when auditing coverage: map each export to implementation file and classify implemented/forwarded/stubbed.

