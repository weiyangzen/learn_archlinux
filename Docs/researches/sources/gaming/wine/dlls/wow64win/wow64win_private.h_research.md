# Research: sources/gaming/wine/dlls/wow64win/wow64win_private.h

Source group: `group-019836-90d26582ad12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wow64win/Makefile.in`
- **Purpose**: Build definition for `wow64win.dll`, the WoW64 bridge layer for win32k-style user/GDI syscalls.
- **Important configuration**
  - `MODULE = wow64win.dll`
  - `IMPORTS = wow64 win32u ntdll` (depends on WoW64 runtime + Win32u syscall surface + ntdll internals)
  - `EXTRADLLFLAGS = -nodefaultlibs` (tight control of linked runtime; avoids default CRT pull-in)
  - `SOURCES = gdi.c syscall.c user.c`
- **Integration role**: Assembles the syscall table glue (`syscall.c`) plus USER/GDI thunk implementations (`user.c`, `gdi.c`) into one DLL exported via spec.
- **Risks / study notes**
  - `-nodefaultlibs` means all required runtime behavior must come from explicit imports; missing symbol regressions are easy to introduce.
  - Source split implies contract boundaries: syscall table wiring (`syscall.c`) must stay aligned with wrapper coverage in `user.c`/`gdi.c`.

## `sources/gaming/wine/dlls/wow64win/gdi.c`
- **Purpose**: 32-bit-to-64-bit thunk layer for many `NtGdi*` and `NtGdiDdDDI*` entry points under WoW64.
- **Important symbols / patterns**
  - Local 32-bit mirror structs: `BITMAP32`, `OUTLINETEXTMETRIC32`, and many inline D3DKMT “*_32” layouts.
  - Core arg readers from private header: `get_ulong`, `get_handle`, `get_ptr`.
  - Pointer/size adapters: `addr_32to64`, `size_32to64`, `put_addr`, `put_size`, `objattr_32to64`.
  - Handle-type branch logic in `wow64_NtGdiExtGetObjectW()` via `gdi_handle_type()`.
- **Dependencies**
  - Headers: `ntgdi.h`, `ddk/d3dkmthk.h`, Wine wow64 private helpers.
  - Runtime APIs: `NtGdi*`, `NtGdiDdDDI*`, temporary allocator `Wow64AllocateTemp`.
- **Integration role**
  - Converts packed 32-bit caller arguments into native 64-bit structs for kernel/user-mode graphics paths.
  - Handles bidirectional marshalling for outputs (handles, pointers, nested structs, variable-size buffers).
- **Risks**
  - High fragility in variable-length D3DKMT marshalling; any size/layout mismatch can corrupt memory.
  - Several repeated allocation/copy idioms are easy to get wrong during edits (count-vs-bytes, per-element copy/indexing).
  - Mixed pointer/handle casts are correctness-sensitive, especially for callback-returned handles/pointers.
- **Study notes**
  - Focus first on `wow64_NtGdiExtGetObjectW`, `wow64_NtGdiGetOutlineTextMetricsInternalW`, and D3DKMT `Create/OpenResource*` family for complex translation logic.
  - Build a checklist of “in param”, “out param”, and “in/out param” fields per thunk before modifications.

## `sources/gaming/wine/dlls/wow64win/syscall.c`
- **Purpose**: Registers the win32 syscall table for WoW64 and provides default stub behavior for unimplemented wrappers.
- **Important symbols**
  - `stub_syscall()` raises `EXCEPTION_WINE_STUB` with module `"win32u"` and syscall name.
  - `SYSCALL_STUB` + `ALL_SYSCALL_STUBS` macro expansion builds fallback wrappers.
  - `win32_syscalls[]` and `arguments[]` generated from `ALL_SYSCALLS32`.
  - Exported service table: `const SYSTEM_SERVICE_TABLE sdwhwin32`.
  - `DllMain()` sets `Peb->KernelCallbackTable = user_callbacks`.
- **Dependencies**
  - `win32syscalls.h` macro lists, `RtlRaiseException`, `LdrDisableThreadCalloutsForDll`, TEB/PEB internals.
- **Integration role**
  - Central dispatch table consumed by WoW64 syscall machinery.
  - Hooks USER callback table early during process attach.
- **Risks / study notes**
  - Syscall order and argument-count table must match `ALL_SYSCALLS32` exactly; drift causes hard-to-debug ABI breakage.
  - Callback table assignment in `DllMain` is critical bootstrap behavior; regressions affect all USER callbacks.

## `sources/gaming/wine/dlls/wow64win/user.c`
- **Purpose**: Massive WoW64 thunk layer for `NtUser*` APIs plus callback dispatch/marshalling for window proc and hook paths.
- **Important symbols / architecture**
  - Large set of 32-bit mirror structs (`MSG32`, `CREATESTRUCT32`, `WINDOWPOS32`, `RAWINPUT*32`, etc.).
  - Core converters: `msg_32to64`, `msg_64to32`, `createstruct_*`, `winpos_*`, `paintstruct_32to64`, hook/message packing helpers.
  - Callback pipeline:
    - `dispatch_callback()` -> `Wow64KiUserCallbackDispatcher()` -> `NtCallbackReturn()`
    - specialized callback handlers (`wow64_NtUserCallWinProc`, `wow64_NtUserCallWindowsHook`, drag/drop, IME, DDE, etc.).
  - Exported callback array: `ntuser_callback user_callbacks[NtUserCallCount] = { ... }`.
  - General syscall thunk pattern: parse `UINT *args`, convert, call `NtUser*`, convert outputs back.
- **Dependencies**
  - `ntuser.h`, `shellapi.h`, `shlobj.h`, Wine debug channel, wow64 private helpers.
  - Heavy reliance on Win32 message constants and struct ABI details.
- **Integration role**
  - Primary boundary adapter for 32-bit user32 clients running on 64-bit Wine.
  - Ensures callback data and message payloads preserve expected 32-bit wire format.
- **Risks**
  - Message-specific packing/unpacking is brittle; missing a message case or mis-sized struct can break app behavior subtly.
  - Raw Input and hook structs are ABI-sensitive and security-relevant (buffer sizing, header-size checks).
  - Error propagation depends on `set_last_error32`; missed paths can produce confusing app-visible failures.
- **Study notes**
  - Prioritize review of:
    - `packed_message_64to32()` / `packed_result_32to64()`
    - `message_call_32to64()`
    - RAWINPUT (`GetRawInputData/Buffer/DeviceList`, `RegisterRawInputDevices`)
    - Hook/callback conversion code paths.
  - When extending behavior, add conversion symmetry checks (32->64->32 round-trip where possible).

## `sources/gaming/wine/dlls/wow64win/wow64win.spec`
- **Purpose**: Module export spec exposing the system service table symbol(s).
- **Important symbols**
  - `@ extern sdwhwin32`
  - Commented `#@ extern sdwhcon` suggests optional/legacy companion table not currently exported here.
- **Integration role**: Makes `sdwhwin32` visible to the loader/dispatcher side that binds WoW64 syscall tables.
- **Risks / study notes**
  - Export name/signature drift breaks runtime binding even if C code compiles.
  - Keep spec aligned with `syscall.c` symbol names and intended table ownership.

## `sources/gaming/wine/dlls/wow64win/wow64win_private.h`
- **Purpose**: Shared WoW64 thunk utilities/types for this DLL.
- **Important symbols**
  - Declares all `wow64_*` syscall wrappers via `ALL_SYSCALLS32`.
  - `extern ntuser_callback user_callbacks[]`.
  - `OBJECT_ATTRIBUTES32` and wrapper `struct object_attr64`.
  - Inline arg readers: `get_ulong`, `get_handle`, `get_ptr`.
  - Conversion helpers:
    - pointer/size: `addr_32to64`, `size_32to64`, `put_addr`, `put_size`
    - string/security/object attrs: `unicode_str_32to64`, `secdesc_32to64`, `objattr_32to64`
    - WoW64 last error bridge: `set_last_error32`.
- **Dependencies**
  - `../win32u/win32syscalls.h`, `ntuser.h`, TEB/TEB32 layout.
- **Integration role**
  - Centralizes ABI conversion primitives reused across `gdi.c` and `user.c`.
  - Defines correctness baseline for 32/64 structure interop.
- **Risks / study notes**
  - These helpers are transitive-critical: a bug here propagates across hundreds of thunks.
  - `objattr_32to64` intentionally returns a minimal zeroed `OBJECT_ATTRIBUTES` on bad `Length`; callers must tolerate that behavior.

