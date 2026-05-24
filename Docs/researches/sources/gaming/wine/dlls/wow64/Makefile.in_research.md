# Research: sources/gaming/wine/dlls/wow64/Makefile.in

Source group: `group-019833-e82fbeb762f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wow64/Makefile.in`
- **Purpose**: Build definition for `wow64.dll` (Wine WoW64 thunk layer).
- **Important symbols/configuration**:
  - `MODULE = wow64.dll`
  - `IMPORTLIB = wow64`
  - `IMPORTS = ntdll` (all wrappers forward into native `Nt*` entrypoints)
  - `EXTRADLLFLAGS = -nodefaultlibs` (minimal runtime/link surface)
  - `SOURCES`: split by subsystem (`file`, `process`, `registry`, `security`, `sync`, `syscall`, plus others not in this work item).
- **Dependencies**: hard dependency on `ntdll`; internal dependency across source files via `wow64_private.h`.
- **Integration role**: central dispatch/translation DLL for 32-bit guest -> host NT syscall behavior in Wine.
- **Risks**: missing/partial source modules directly translate to syscall coverage gaps.
- **Study notes**: this file is a subsystem map; use it as index for capability ownership.

## `sources/gaming/wine/dlls/wow64/file.c`
- **Purpose**: WoW64 wrappers for NT file/IO syscalls plus filesystem redirection logic (`system32`/`syswow64` behavior).
- **Important symbols/configuration**:
  - Redirection state: `windir_id`, `sysdir_id`, `init_file_redirects()`.
  - Path helpers: `starts_with_path()`, `replace_path()`, `get_file_redirect()`.
  - Redirection controls:
    - honors `WOW64_TLS_FILESYSREDIR` (disable flag),
    - special-cases `sysnative`,
    - excludes known non-redirect paths (`catroot`, `drivers\etc`, etc.).
  - Wrapper pattern: parse 32-bit args (`get_ptr/get_ulong/get_handle`), convert structs (`objattr_32to64_redirect`, `iosb_32to64`), call `Nt*`, write back (`put_handle`, `put_iosb`).
  - Notable class handling in `wow64_NtSetInformationFile()` for rename/link/completion info conversions.
- **Dependencies**: `ntdll` file APIs, TEB TLS slots, conversion helpers from `wow64_private.h`, machine dir via `get_machine_wow64_dir(current_machine)`.
- **Integration role**: key correctness layer for app-visible filesystem virtualization and ABI-safe file syscall marshalling.
- **Risks**:
  - Redirection behavior is path-sensitive and object-ID-sensitive; corner cases around rooted handles/relative paths.
  - Several info classes unsupported -> `STATUS_INVALID_INFO_CLASS`.
  - Manual buffer sizing/packing can cause truncation/mismatch bugs if assumptions drift.
- **Study notes**: read `get_file_redirect()` first; most wrapper code is mechanical after that.

## `sources/gaming/wine/dlls/wow64/process.c`
- **Purpose**: WoW64 wrappers for process/thread creation, query, and control; extensive 32<->64 struct translation.
- **Important symbols/configuration**:
  - WoW64 target checks: `is_process_wow64()`, `is_process_id_wow64()`.
  - Create-process conversion pipeline:
    - `process_params_32to64()`
    - `ps_attributes_32to64()` / `put_ps_attributes()`
    - `put_ps_create_info()`
  - Address fixups for guest-visible pointers (`PebBaseAddress + 0x1000`, TEB + `0x2000`).
  - `NtCreateThreadEx` restricted to WoW64 target process; otherwise `STATUS_ACCESS_DENIED`.
  - Broad class-switch logic in `NtQueryInformationProcess/Thread` and `NtSetInformationProcess/Thread`.
- **Dependencies**: `ntdll` process/thread APIs, many struct converters from `wow64_private.h`, file redirection hook in image-name attributes.
- **Integration role**: governs guest process lifecycle semantics and compatibility for debugger/runtime expectations.
- **Risks**:
  - Stubbed/unimplemented paths (`NtCreateThread`, several info classes) can break edge tooling.
  - Hardcoded offset adjustments (`+0x1000/+0x2000`) are ABI assumptions.
  - Complex attribute translation may silently mis-handle uncommon attribute types.
- **Study notes**: track all switch defaults returning `STATUS_INVALID_INFO_CLASS`; they define current compatibility boundary.

## `sources/gaming/wine/dlls/wow64/registry.c`
- **Purpose**: WoW64 wrappers for registry NT calls, mostly thin pass-through with pointer/string conversion.
- **Important symbols/configuration**:
  - Consistent open/create pattern with `objattr_32to64`, handle round-tripping.
  - Async notify wrappers convert APC + `IO_STATUS_BLOCK32`.
  - Explicit stub: `wow64_NtQueryMultipleValueKey()` logs `FIXME` and returns success.
- **Dependencies**: `ntdll` registry APIs, shared conversion helpers.
- **Integration role**: registry syscall ABI bridge for 32-bit callers.
- **Risks**:
  - `NtQueryMultipleValueKey` stub-success is behavior-risky (appears successful without full work).
  - Limited class-specific adaptation means reliance on binary layout compatibility for many payloads.
- **Study notes**: this file is mostly straightforward; prioritize auditing stubs and return semantics.

## `sources/gaming/wine/dlls/wow64/security.c`
- **Purpose**: WoW64 wrappers for token/security descriptor/access-check syscalls.
- **Important symbols/configuration**:
  - Converters: `token_groups_32to64()`, `objtypelist_32to64()`, plus many helper converters from `wow64_private.h`.
  - Large `NtQueryInformationToken` class switch with custom repacking for SID-bearing structures (`TokenUser`, `TokenGroups`, `TokenOwner`, etc.).
  - `NtSetInformationToken` supports limited classes (`IntegrityLevel`, `SessionId`, `DefaultDacl`).
  - Stubs: `NtAdjustGroupsToken` (not implemented), `NtCreateLowBoxToken` (stubbed success with zero handle).
- **Dependencies**: `ntdll` token/security APIs, SID/ACL layout assumptions, temp allocator.
- **Integration role**: security-sensitive marshalling boundary for authentication/authorization data.
- **Risks**:
  - Stubbed success paths can create false capability signals.
  - SID/ACL buffer repacking is fragile if alignment/size assumptions are wrong.
  - Unsupported token info classes return errors that apps may not tolerate.
- **Study notes**: pay attention to length calculations and `retlen` behavior; token APIs are caller-size-sensitive.

## `sources/gaming/wine/dlls/wow64/struct32.h`
- **Purpose**: Canonical 32-bit structure definitions used by WoW64 thunk code.
- **Important symbols/configuration**:
  - Core ABI types: `OBJECT_ATTRIBUTES32`, `IO_STATUS_BLOCK32`, `PROCESS_BASIC_INFORMATION32`, `THREAD_BASIC_INFORMATION32`, `PS_*32`, token structs, job structs, system info structs, debug event structs.
  - Encodes pointer truncation model (`ULONG` pointer fields) and 32-bit packing expectations.
- **Dependencies**: Windows NT type headers (`winnt.h`, `winternl.h`) and constants/macros referenced by wrapper C files.
- **Integration role**: contract layer for every 32<->64 conversion path across the module.
- **Risks**:
  - Any layout mismatch vs expected guest ABI causes systemic corruption.
  - Bitfield/align-sensitive structs (`MEM_EXTENDED_PARAMETER32`, processor topology structs) are particularly brittle.
- **Study notes**: treat as source-of-truth for conversion correctness; verify offsets when debugging marshalling issues.

## `sources/gaming/wine/dlls/wow64/sync.c`
- **Purpose**: WoW64 wrappers for synchronization/object-manager/debug-port/transaction syscalls plus several complex query converters.
- **Important symbols/configuration**:
  - Converters: `put_object_type_info()`, job limit converters, `put_section_image_info()`.
  - Complex repacking:
    - `NtQueryDirectoryObject` 64->32 entry/string pool remap with truncation handling.
    - `NtQueryObject` for name/type/types info.
    - `NtQueryInformationJobObject` / `NtSetInformationJobObject` class-specific mapping.
  - Debug filtering helpers:
    - `get_image_machine()`
    - `filter_out_state_change()`
    - used by `wow64_NtWaitForDebugEvent()` to suppress foreign-machine events.
  - Many LPC/port APIs are stubs (`NtConnectPort`, `NtReplyPort`, etc.).
- **Dependencies**: `ntdll` sync/object/debug APIs, conversion helpers, global `current_machine`.
- **Integration role**: broad kernel-object compatibility surface; also enforces debug-event machine filtering for mixed-arch contexts.
- **Risks**:
  - Multiple stubbed LPC paths reduce IPC compatibility.
  - Manual size/accounting code in directory/object queries is high-risk for off-by-one/truncation issues.
  - Debug-event filtering could hide events unexpectedly if machine detection fails.
- **Study notes**: `NtQueryDirectoryObject` and `NtWaitForDebugEvent` are highest-value deep-dive targets.

## `sources/gaming/wine/dlls/wow64/syscall.c`
- **Purpose**: Core WoW64 runtime/bootstrap and syscall dispatcher; initializes CPU backend, dispatch tables, exception/APC/callback transitions, and temp-memory lifecycle.
- **Important symbols/configuration**:
  - Global execution context: `native_machine`, `current_machine`, `args_alignment`, `highest_user_address`, `default_zero_bits`.
  - Syscall dispatch:
    - `syscall_thunks[]` from `ALL_SYSCALLS32`
    - `syscall_args[]`
    - `syscall_tables[]`
    - entrypoint `Wow64SystemServiceEx()`.
  - Temp allocator lifecycle: `Wow64AllocateTemp()` + `free_temp_data()` on each syscall completion.
  - CPU backend integration via dynamically loaded dll (`wow64cpu.dll`/`xtajit.dll`/`wowarmhw.dll`) and function pointers (`pBTCpu*`).
  - Process/thread bootstrap: `process_init()`, `thread_init()`, `Wow64LdrpInitialize()`.
  - 32-bit transition mechanics: APC (`Wow64ApcRoutine`), user callbacks (`Wow64KiUserCallbackDispatcher`), exception translation (`raise_exception`, `Wow64PassExceptionToGuest`, `Wow64PrepareForException`), simulation loop (`cpu_simulate`).
  - Cross-process JIT/work notifications: `create_cross_process_work_list()`, `Wow64ProcessPendingCrossProcessItems()`.
- **Dependencies**: `ntdll` loader/syscall infra, arch-specific asm glue, TEB TLS slots, wow64 private contracts, backend DLL exports.
- **Integration role**: architectural heart of `wow64.dll`; all subsystem wrappers rely on this initialization and dispatch infrastructure.
- **Risks**:
  - Heavy arch-specific assembly paths (x64/aarch64) are correctness-critical and hard to validate.
  - Dynamic export lookup failures terminate process.
  - Callback/APC/exception stack fabrication is fragile to ABI drift.
  - Stub syscall generation (`ALL_SYSCALL_STUBS`) intentionally traps via exception for unimplemented paths.
- **Study notes**: understand `process_init()` and `Wow64SystemServiceEx()` first, then exception/callback paths; they explain most global behavior and failure modes.

