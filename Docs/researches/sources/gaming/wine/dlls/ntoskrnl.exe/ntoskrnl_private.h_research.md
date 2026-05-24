# Research: sources/gaming/wine/dlls/ntoskrnl.exe/ntoskrnl_private.h

Source group: `group-019268-749a4b49bb0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntoskrnl.exe/Makefile.in`

- **Purpose:** Build definition for Wine’s `ntoskrnl.exe` module and its import library (`ntoskrnl`).
- **Important symbols/configuration:** `MODULE`, `IMPORTLIB`, eager imports (`advapi32`, `hal`, `msvcrt`), delay imports (`rpcrt4`, `setupapi`), `VER_PRODUCTVERSION = 6,1,7601,21863` (Windows 7 SP1-era compatibility target), and source list (`instr.c`, `ntoskrnl.c`, `plugplay.idl`, `pnp.c`, `sync.c`).
- **Dependencies:** Links core Win32/NT runtime libs and HAL shim; build depends on IDL generation for Plug and Play interfaces.
- **Integration role:** Declares the composition of the ntoskrnl compatibility layer exposed to Windows drivers under Wine.
- **Risks:** Version pinning and import choices can affect driver behavior expectations; `pnp.c`/`sync.c` are integral but not shown here.
- **Study notes:** Cross-check this file against `.spec` exports and implemented symbols to spot ABI drift.

## `sources/gaming/wine/dlls/ntoskrnl.exe/instr.c`

- **Purpose:** Emulates privileged CPU instructions in user mode via vectored exception handling.
- **Important symbols/configuration:** `emulate_instruction()`, `vectored_handler()`, ModRM/SIB decoders (`INSTR_GetOperandAddr`), register write helpers (`store_reg_word/byte`), CR0 flags, x64 shared-data mapping (`user_shared_data` vs `wine_user_shared_data`), `MSR_LSTAR`, and `fake_syscall_function()`.
- **Dependencies:** Uses `CONTEXT`, exception records, Wine debug channels, and architecture-specific inline asm/parsing.
- **Integration role:** Lets kernel drivers that execute privileged ops (`mov cr/dr`, `rdmsr`, `cli/sti`, shared-user-data reads) continue running inside Wine’s user-space kernel emulation.
- **Risks:** Partial instruction coverage, many synthetic return values, `FIXME` placeholders, assumption that segment bases are zero, and architecture-specific edge cases can cause subtle driver misbehavior.
- **Study notes:** Verify exactly which game anti-cheat/driver paths rely on these emulations; review x86 vs x64 behavioral differences (x64 adds shared-data and `rdmsr` handling).

## `sources/gaming/wine/dlls/ntoskrnl.exe/ntoskrnl.c`

- **Purpose:** Main implementation of Wine’s `ntoskrnl.exe` compatibility surface: object model, IRP dispatching, driver load/unload lifecycle, process/thread abstractions, memory/pool APIs, and many kernel exports.
- **Important symbols/configuration:**  
  - Core globals: `KeTickCount`, `KeServiceDescriptorTable`, `PsInitialSystemProcess`, `NtBuildNumber`.  
  - Object framework: `alloc_kernel_object()`, `ObReferenceObject()`, `ObDereferenceObject()`, `kernel_object_from_handle()`, `OBJECT_TYPE`-backed constructors.  
  - Driver/device lifecycle: `IoCreateDriver()`, `IoCreateDevice()`, `IoDeleteDevice()`, `ZwLoadDriver()`, `ZwUnloadDriver()`, red-black tree `wine_drivers`.  
  - IRP bridge: `wine_ntoskrnl_main_loop()`, `dispatch_*` handlers, `IoCallDriver()`, `IoCompleteRequest()`, completion callback path to wineserver.  
  - Loader hooks: `ldr_notify_callback()` relocation/security-cookie patching, image-load notify callbacks.  
  - DPC emulation: `KeGenericCallDpc()` + barrier helpers.
- **Dependencies:** Heavy use of wineserver RPC macros, SCM (`winsvc`), registry APIs, ntdll loader/system calls, threadpool APIs, DDK/WDM types.
- **Integration role:** Central bridge between Windows kernel-driver semantics and Wine user-space runtime/server, plus exported API backing for the `.spec` contract.
- **Risks:** Large number of stubs/semi-stubs returning success or partial behavior, approximate kernel semantics (IRQL/APC/stack/locking), and synthetic object/process/thread models may satisfy load-time checks but fail under complex drivers.
- **Study notes:** Prioritize auditing non-stub hot paths: IRP completion/cancel races, driver unload ordering, and SCM/registry-based module path resolution.

## `sources/gaming/wine/dlls/ntoskrnl.exe/ntoskrnl.exe.spec`

- **Purpose:** Export map and ABI contract for `ntoskrnl.exe` in Wine.
- **Important symbols/configuration:** Massive symbol list with calling conventions (`stdcall`, `cdecl`, `fastcall`), arch guards (`-arch=i386`, `-arch=win64`, etc.), aliases to implemented functions (`NTOSKRNL_*`, `Rtl*`, `Nt*`), `extern` globals, and many `stub` entries.
- **Dependencies:** Ties together implementations across `ntoskrnl.c` and other Wine modules (`ntdll`, CRT, HAL, etc.).
- **Integration role:** Determines what Windows drivers can import and how calls are marshaled; critical for binary compatibility.
- **Risks:** Signature/calling-convention mismatch is high-impact; `stub` exports can defer failures to runtime and make compatibility debugging harder.
- **Study notes:** Compare frequently-used driver imports against real implementations (not just exported presence) to identify high-value gap closures.

## `sources/gaming/wine/dlls/ntoskrnl.exe/ntoskrnl_private.h`

- **Purpose:** Internal shared header for ntoskrnl implementation details.
- **Important symbols/configuration:**  
  - `_OBJECT_TYPE` (name/constructor/release callbacks).  
  - Minimal `_EPROCESS`, `_KTHREAD`, `_ETHREAD` layouts used by Wine.  
  - `DECLARE_CRITICAL_SECTION` helper macro.  
  - Internal structs `wine_driver`, `wine_device`, and service root constant `servicesW`.
- **Dependencies:** Pulls Win32/NT/DDK headers plus Wine utilities (`asm`, `debug`, `list`, `rbtree`).
- **Integration role:** Defines internal contracts used by `ntoskrnl.c` and related compilation units (`pnp.c`, `sync.c`).
- **Risks:** Intentional structural simplification vs real Windows kernel types can break drivers that rely on undocumented layout/behavior.
- **Study notes:** Track every place these private structs cross module boundaries or are cast from opaque pointers.

## `sources/gaming/wine/dlls/ntoskrnl.exe/plugplay.idl`

- **Purpose:** Build-time IDL shim to include Wine Plug and Play RPC/interface definitions.
- **Important symbols/configuration:** `#pragma makedep client` and `#include "wine/plugplay.idl"`.
- **Dependencies:** External IDL definition at `wine/plugplay.idl`; MIDL/Wine IDL generation pipeline.
- **Integration role:** Ensures ntoskrnl build pulls the client-side PnP interface artifacts needed by this module.
- **Risks:** Thin wrapper means compatibility depends almost entirely on upstream `wine/plugplay.idl`.
- **Study notes:** Inspect generated outputs and consuming code (`pnp.c`) to understand actual runtime PnP message flow.

