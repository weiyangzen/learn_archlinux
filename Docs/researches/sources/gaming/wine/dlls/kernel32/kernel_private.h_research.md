# Research: sources/gaming/wine/dlls/kernel32/kernel_private.h

Source group: `group-018945-50459d6cd1b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernel32/Makefile.in`
- **Purpose:** Build recipe for `kernel32.dll` within Wine’s `dlls/kernel32` subtree.
- **Key config/symbols:** `MODULE=kernel32.dll`, `IMPORTLIB=kernel32`, `IMPORTS=kernelbase ntdll`, `EXTRADEFS=-D_KERNEL32_ -D_NORMALIZE_`.
- **Build/link behavior:** Uses `-nodefaultlibs` and explicit PE image bases (`0x7b800000` i386, `0x178000000` x86_64), reducing accidental CRT/default-lib coupling.
- **Integration role:** Declares core source units (`atom.c`, `file.c`, `heap.c`, `module.c`, etc.) that implement exported Win32 API surface.
- **Risks:** Fixed image-base assumptions and no-default-libs increase fragility if import/dependency sets drift.
- **Study notes:** Treat this as the module boundary map; it tells you what code is “owned” by kernel32 vs imported from kernelbase/ntdll.

## `sources/gaming/wine/dlls/kernel32/atom.c`
- **Purpose:** Implements local/global atom-table APIs (`AddAtom*`, `FindAtom*`, `GetAtomName*`, delete/init paths).
- **Important symbols:** `MAX_ATOM_LEN`, `check_integral_atom()`, `get_local_table()`, `set_ntstatus()`.
- **Dependencies:** NTDLL atom syscalls (`NtAddAtom`, `NtFindAtom`, `NtQueryInformationAtom`, `NtDeleteAtom`) and RTL local-table APIs (`RtlCreateAtomTable`, `RtlAddAtomToAtomTable`, etc.).
- **Integration role:** Bridges Win32 ANSI/Unicode atom APIs to NT atom primitives and Wine error translation.
- **Risks:** Length/termination edge cases differ between `A` and `W` variants; several APIs use page-fault guards for invalid pointers; truncation behavior is compatibility-sensitive.
- **Study notes:** Local-table lifecycle is lazy singleton per process; integral-atom (`HIWORD==0`) handling is central to API semantics.

## `sources/gaming/wine/dlls/kernel32/comm.c`
- **Purpose:** Serial/COMM DCB parsing and configuration helpers (`BuildCommDCB*`, `CommConfigDialog*`, default config APIs).
- **Important symbols:** `COMM_Parse*` helpers, `COMM_BuildOldCommDCB`, `COMM_BuildNewCommDCB`, `lpszSerialUI=L"serialui.dll"`.
- **Dependencies:** NTDLL string conversion (`RtlCreateUnicodeStringFromAsciiz`), dynamic loading (`LoadLibraryW`, `GetProcAddress`) of `serialui.dll` driver entrypoints.
- **Integration role:** Maintains Windows-compatible parsing for legacy and extended DCB strings; delegates UI/default-port config to external serial UI DLL.
- **Risks:** Parser strictness and token handling can cause app-compat breaks; behavior intentionally mirrors NT/9x quirks; external DLL dependency may fail silently except via `LastError`.
- **Study notes:** This file is mostly compatibility grammar logic, not I/O primitives themselves.

## `sources/gaming/wine/dlls/kernel32/computername.c`
- **Purpose:** ANSI wrappers and compatibility behavior for computer-name APIs.
- **Important symbols:** `GetComputerNameA/W`, `DnsHostnameToComputerNameA/W`.
- **Dependencies:** Imports `GetComputerNameExW` and `DnsHostnameToComputerNameExW`; uses ACP conversions and Wine exception guards.
- **Integration role:** Adapts Unicode core paths to ANSI callers and maps error semantics (e.g., `ERROR_MORE_DATA` to `ERROR_BUFFER_OVERFLOW`).
- **Risks:** `DnsHostnameToComputerNameA` currently returns `TRUE` unconditionally at function end, even when conversion path may fail after initial validation.
- **Study notes:** Small wrapper file; correctness depends heavily on imported `ExW` implementations.

## `sources/gaming/wine/dlls/kernel32/console.c`
- **Purpose:** Implements select console helpers and undocumented handle wrappers.
- **Important symbols:** `OpenConsoleW`, `VerifyConsoleIoHandle`, `DuplicateConsoleHandle`, `GetConsoleInputWaitHandle`.
- **Dependencies:** Console device IOCTL via `NtDeviceIoControlFile` and `IOCTL_CONDRV_GET_MODE`; many APIs imported from kernelbase.
- **Integration role:** Provides compatibility shims plus a set of stubs (`SetConsoleIcon`, `SetConsoleFont`, keyboard layout name APIs).
- **Risks:** Stubbed functions often return success/failure placeholders that can mislead feature-detection logic in apps.
- **Study notes:** Distinguish implemented handle/path primitives from UX/font APIs that remain partial/stubbed.

## `sources/gaming/wine/dlls/kernel32/debugger.c`
- **Purpose:** Debug-output and debugger-control APIs (`OutputDebugStringA`, `DebugBreakProcess`, `DebugSetProcessKillOnExit`).
- **Important symbols:** `debug_exception_handler`, `dummy = RtlUnwind`, DBWIN named objects (`DBWinMutex`, `DBWIN_BUFFER`).
- **Dependencies:** Exception flow (`RaiseException DBG_PRINTEXCEPTION_C`), debug object syscalls (`DbgUiIssueRemoteBreakin`, `NtSetInformationDebugObject`), named shared-memory/event IPC.
- **Integration role:** Emulates Windows dual-path debug output: debugger exception first, DBWIN monitor fallback.
- **Risks:** Global static init (`mutex_inited`) has weak synchronization; IPC object availability and timing (`WaitForSingleObject` timeouts) affect observability.
- **Study notes:** This is a compatibility-heavy behavior clone, not just a logger.

## `sources/gaming/wine/dlls/kernel32/file.c`
- **Purpose:** Legacy file APIs (`_l*`, `OpenFile`) plus filename conversion helpers and misc file/time utilities.
- **Important symbols:** `create_file_OF`, `FILE_name_AtoW`, `FILE_name_WtoA`, `KERNEL32_DeviceIoControl`, `OpenFile`.
- **Dependencies:** Win32 file APIs, NTDLL RTL conversion routines, heap/user-value coupling via other modules.
- **Integration role:** Supports old Win16/Win9x-era semantics still used by installers and legacy apps.
- **Risks:** Old `OpenFile` mode matrix is subtle (`OF_*` combos, `OF_VERIFY` behavior); error mapping and path buffer limits can diverge from modern expectations.
- **Study notes:** `FILE_name_AtoW/WtoA` are foundational and reused by many ANSI wrappers elsewhere.

## `sources/gaming/wine/dlls/kernel32/heap.c`
- **Purpose:** Heap object APIs and Global/Local memory-handle compatibility layer.
- **Important symbols:** `struct mem_entry`, `kernelbase_global_data`, `unsafe_mem_from_HLOCAL`, `GlobalReAlloc`, `GlobalFlags`, `LocalHandle`, `GlobalMemoryStatus`.
- **Dependencies:** NTDLL heap/RTL routines (`RtlCreateHeap`, `RtlDestroyHeap`, `RtlGetUserInfoHeap`), shared kernelbase global metadata.
- **Integration role:** Emulates Win32 movable/fixed handle semantics atop process heap while preserving legacy API contracts.
- **Risks:** Handle-vs-pointer discrimination is bit-pattern sensitive; race/validation correctness depends on heap locking discipline.
- **Study notes:** The `GlobalMemoryStatus` section intentionally reproduces historical Windows quirks and app-specific compatibility hacks.

## `sources/gaming/wine/dlls/kernel32/kernel32.spec`
- **Purpose:** Export definition map (names, ordinals, calling conventions, forwarders, stubs) for `kernel32.dll`.
- **Important symbols/config:** Ordinal-preserving Win95 exports; many `-import` forwarders to kernelbase/ntdll; explicit stubs and private i386 thunk entries.
- **Dependencies:** Heavy forwarding to `kernelbase`, `ntdll`, and `krnl386.exe16` for legacy thunking.
- **Integration role:** ABI contract source of truth; determines what kernel32 implements locally vs forwards.
- **Risks:** Any ordinal/name/signature drift can break binary compatibility; stubs can satisfy linkage while breaking runtime feature use.
- **Study notes:** Read this first when tracing an API: it tells you whether to inspect kernel32 C code or forwarded target module.

## `sources/gaming/wine/dlls/kernel32/kernel_main.c`
- **Purpose:** Process attach/detach initialization and a few core utility exports (`MulDiv`, quota/policy stubs).
- **Important symbols:** `process_attach()`, `copy_startup_info()`, i386 `set_entry_point()`, global `startup_infoA`, `DllMain`.
- **Dependencies:** PEB/process params, `NtQuerySystemInformation`, `KernelBaseGetGlobalData`, loader internals (`LdrFindEntryForAddress`).
- **Integration role:** Establishes kernel32 runtime state (`system_info`, shared global-data pointer, startup info copy).
- **Risks:** i386 export patching for compatibility (`FT_Thunk`) is delicate; startup info stores converted ANSI strings with lifetime assumptions.
- **Study notes:** This file is the init spine; many later modules rely on globals set here.

## `sources/gaming/wine/dlls/kernel32/kernel_private.h`
- **Purpose:** Private cross-file kernel32 declarations and helpers.
- **Important symbols:** `struct kernelbase_global_data`, `KernelBaseGetGlobalData()`, `set_ntstatus()`, `system_info`, filename conversion prototypes.
- **Dependencies:** Couples kernel32 code to kernelbase-internal shared memory layout (`mem_entries` range).
- **Integration role:** Centralizes NTSTATUS→Win32 error translation idiom used throughout module.
- **Risks:** Marked “not compatible with windows”; private struct layout drift between kernelbase and kernel32 is a hard failure risk.
- **Study notes:** `set_ntstatus()` is pervasive; understanding it simplifies error-path reasoning in all files.

## `sources/gaming/wine/dlls/kernel32/locale.c`
- **Purpose:** ANSI-side NLS/locale wrappers and enum adapters around Unicode/internal NLS engines.
- **Important symbols:** `get_lcid_codepage`, `SetLocaleInfoA`, `GetCPInfoExA`, `FoldStringA`, `GetNumberFormatA`, `GetCurrencyFormatA`, `Internal_Enum*` externs.
- **Dependencies:** Imported Unicode APIs and internal NLS helpers (`NlsValidateLocale`, `Internal_Enum...`).
- **Integration role:** Preserves legacy ANSI locale behavior while funneling logic through W/internal implementations.
- **Risks:** Fixed-size temporary buffers in formatting paths; strict flag validation can differ from app expectations; `InvalidateNLSCache` stub returns failure.
- **Study notes:** Most complexity is conversion correctness and flag compatibility, not locale algorithms themselves.

## `sources/gaming/wine/dlls/kernel32/lzexpand.c`
- **Purpose:** Legacy LZ (SZDD) decompression API set (`LZInit`, `LZRead`, `LZSeek`, `LZCopy`, `LZOpenFile*`, `GetExpandedName*`).
- **Important symbols:** `struct lzstate`, `MAX_LZSTATES=16`, handle range `0x400+`, `LZMagic`, decompression table logic (`LZ_TABLE_SIZE`).
- **Dependencies:** Old `_l*` file APIs, heap allocation, file-time copying.
- **Integration role:** Keeps Win16/installer-era compressed-file workflows functional.
- **Risks:** Global `lzstates` table is process-wide and unsynchronized; decompressor state reset/seek behavior is complex and compatibility-sensitive.
- **Study notes:** Non-LZ files pass through transparently; compressed-handle indirection is key to tracing behavior.

## `sources/gaming/wine/dlls/kernel32/module.c`
- **Purpose:** Module/loader helper APIs (`Get/SetDllDirectory*`, `GetBinaryType*`, `GetProcAddress` wrapper logic).
- **Important symbols:** `get_proc_address()`, architecture-specific `GetProcAddress` asm wrappers, `LdrGetDllDirectory`, `LdrGetProcedureAddress`.
- **Dependencies:** NTDLL loader and section APIs (`NtCreateSection`, `NtQuerySection`, `Ldr*`), filename conversion helper from `file.c`.
- **Integration role:** Bridges Win32 module API expectations to native loader internals; includes ABI workaround for Delphi delay-load on x86_64/arm64ec.
- **Risks:** Binary-type classification relies on NT status codes and extension heuristics (`.com`, `.pif`); architecture-specific asm wrappers are high-risk for calling convention regressions.
- **Study notes:** `GetProcAddress` here is more than a thin forwarder due to compatibility-preservation wrappers.

## `sources/gaming/wine/dlls/kernel32/path.c`
- **Purpose:** ANSI path/file wrapper APIs, transacted API fallbacks, DOS/Unix path conversion helpers.
- **Important symbols:** `copy_filename_WtoA`, `GetShortPathNameA`, `wine_get_unix_file_name`, `wine_get_dos_file_name`, multiple `*Transacted*` semi-stubs.
- **Dependencies:** NT path/object APIs (`RtlDosPathNameToNtPathName_U`, `NtOpenFile`, `NtQueryInformationFile`), conversion helpers in `file.c`.
- **Integration role:** Provides interoperability between DOS/Win paths and Wine Unix backend, plus compatibility shims for transacted Win32 APIs.
- **Risks:** Many transacted APIs ignore transaction handle; semantic mismatch may affect apps relying on transactional guarantees.
- **Study notes:** `wine_get_unix_file_name`/`wine_get_dos_file_name` are Wine extensions, not Windows APIs, and are crucial for host-path bridging.

## `sources/gaming/wine/dlls/kernel32/powermgnt.c`
- **Purpose:** Power management APIs with partial real implementation and several stubs.
- **Important symbols:** `GetSystemPowerStatus`, `SetThreadExecutionState`, `PowerCreateRequest`, `PowerSetRequest`, `PowerClearRequest`.
- **Dependencies:** `NtPowerInformation`, `NtSetThreadExecutionState`, basic kernel object APIs.
- **Integration role:** Supplies baseline power-status behavior for apps; many advanced requests are compatibility placeholders.
- **Risks:** Stubbed request APIs returning success may hide unsupported behavior; `GetDevicePowerState` returns TRUE without real state.
- **Study notes:** Only `GetSystemPowerStatus` and thread execution-state path have meaningful system-backed logic; treat others as emulation scaffolding.

