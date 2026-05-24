# Research: sources/gaming/wine/include/wine/gdi_driver.h

Source group: `group-019998-4217679186c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/wine/afd.h`
- Purpose: Internal AFD (Ancillary Function Driver) socket ioctl contract for Wine, covering both Windows-compatible AFD calls and Wine-specific socket control paths.
- Important symbols/configuration: `IOCTL_AFD_*` legacy/control codes; `AFD_POLL_*` bitmask + `enum afd_poll_bit`; many `*_params` structs with strict `C_ASSERT` sizes; 32/64-bit variants (`*_32`, `*_64`) for pointer-size marshaling; `WINE_AFD_IOC(x)` and large `IOCTL_AFD_WINE_*` option/getset surface.
- Dependencies: `winternl.h`, `winioctl.h`, `mswsock.h`, Winsock types (`WSABUF`, `SOCKET`, `sockaddr`).
- Integration role: Shared ABI between user-mode socket layers and Wine server/driver-side AFD implementation; central for async I/O, polling, connect/accept, socket options, and ancillary send/recvmsg behavior.
- Risks: ABI fragility (packing/size/order changes break interop), pointer truncation hazards across 32/64 conversion structs, opaque `unknown` fields requiring exact compatibility, and large ioctl enum surface easy to desync with implementation.
- Study notes: Track which `IOCTL_AFD_WINE_*` are implemented vs stubs; map each params struct to handler code; verify `#pragma pack(push,4)` consumers; inspect treatment of `AFD_POLL_UNK*` for app compatibility.

### `sources/gaming/wine/include/wine/asm.h`
- Purpose: Cross-platform macro layer for writing inline/embedded assembly in Wine with architecture/ABI-specific symbol naming, function metadata, unwind, and syscall thunk generation.
- Important symbols/configuration: `__ASM_NAME`, `__ASM_LOCAL_LABEL`, `__ASM_CFI`, `__ASM_EHABI`, `__ASM_SEH`; function emitters `__ASM_DEFINE_FUNC`, `__ASM_GLOBAL_FUNC`; pointer/import helpers; x86 stdcall/fastcall/thiscall wrappers; `__ASM_SYSCALL_FUNC` variants for i386/x86_64/arm/arm64/arm64ec.
- Dependencies: Compiler/target predefines (`__GNUC__`, `__clang__`, `__WINE_PE_BUILD`, arch macros), PE/SEH and ELF/Mach-O assembler conventions.
- Integration role: Normalizes low-level entrypoint and syscall thunk generation across Wine’s multi-arch builds, including compatibility constraints (e.g., Chromium syscall thunk expectations).
- Risks: Highly target-conditional; small macro edits can silently break unwind info, calling convention, symbol export names, or syscall trampoline correctness.
- Study notes: Validate generated assembly per target (`objdump`) after edits; pay special attention to PE vs non-PE name decoration and EH/SEH directives.

### `sources/gaming/wine/include/wine/atsvc.idl`
- Purpose: IDL for ATSvc RPC interface (legacy scheduled “AT” job management APIs).
- Important symbols/configuration: `interface atsvc` with `implicit_handle`; status constant `APE_AT_ID_NOT_FOUND`; data structs `AT_ENUM`, `AT_INFO`, `AT_ENUM_CONTAINER`; RPC methods `NetrJobAdd/Del/Enum/GetInfo`.
- Dependencies: `oaidl.idl`, `ocidl.idl`, MIDL/RPC runtime types (`handle_t`, `[string]`, `[size_is]`).
- Integration role: Defines wire contract for netapi-style scheduler RPC compatibility in Wine.
- Risks: Pointer and allocation ownership (`[out] LPAT_INFO *ppAtInfo`), 32/64 `DWORD_PTR JobTime` semantics, and enum pagination (`pResumeHandle`) correctness.
- Study notes: Compare marshalling with Windows behavior for resume handles and `PreferredMaximumLength`; verify Unicode string lifetime rules.

### `sources/gaming/wine/include/wine/condrv.h`
- Purpose: Internal console driver ioctl and data contract for Wine console input/output/server-host communication.
- Important symbols/configuration: `IOCTL_CONDRV_*` groups (common/input/output/connection/server/host); `condrv_handle_t` and `condrv_handle()` conversion; payload structs (`condrv_input_info`, `condrv_output_info`, scroll/fill/title/control-event params); mask flags for selective updates.
- Dependencies: `winioctl.h`, `wincon.h`, Win32 handle/console types.
- Integration role: ABI between console clients, Wine console driver, and host backend; drives mode changes, reads/writes, buffer/window metadata, and control event delivery.
- Risks: Handle narrowing in `condrv_handle()` (intentional invalid sentinel on overflow), variable-length payloads (`title_len`, trailing arrays), and state-sync complexity for window/buffer geometry.
- Study notes: Trace each ioctl consumer path; verify mask-handling for partial updates; test edge cases around wrapped writes and clipping/scroll rectangles.

### `sources/gaming/wine/include/wine/dcetypes.idl`
- Purpose: Shared DCE/RPC primitive type definitions used by RPC IDL interfaces.
- Important symbols/configuration: aliased integer types (`unsigned32`, `u_int64`, etc.), `uuid_p_t`, tower types (`twr_t`, `twr_p_t`), `ndr_context_handle`, NDR representation constants, `ndr_format_t`, RPC interface id/vector structs.
- Dependencies: `wtypes.idl` for `GUID`; MIDL pointer attributes (`[ptr]`, `[unique]`, `size_is`).
- Integration role: Foundational include for other RPC IDLs (e.g., endpoint mapper), ensuring type-level wire compatibility.
- Risks: Changes are high blast-radius; pointer attributes materially affect marshaling; some arrays use legacy comments (`length_is`) instead of strict attributes.
- Study notes: Keep this stable; validate generated stubs when touching typedefs/attributes; map to MS-RPC/NDR expectations.

### `sources/gaming/wine/include/wine/debug.h`
- Purpose: Core Wine debug logging API/macros and debug-string helpers.
- Important symbols/configuration: debug classes (`FIXME/ERR/WARN/TRACE`), channel struct `__wine_debug_channel`, macros `WINE_TRACE/WARN/FIXME/ERR`, channel declaration macros, printf-attribute handling, runtime functions (`__wine_dbg_*`), many `wine_dbgstr_*` formatters (strings, GUID, RECT, VARIANT, etc.).
- Dependencies: C stdarg/stdio, Win32 base types/APIs (`IsBadStringPtr*`), optional OLE/WinRT headers for variant/HSTRING helpers.
- Integration role: Unified diagnostics surface across Wine modules with compile-time and runtime filtering.
- Risks: Helper functions use fixed-size stack buffers (truncation by design); pointer-probing APIs can behave differently across environments; heavy logging paths may impact perf/thread contention.
- Study notes: Check which channels are enabled at runtime; use helper APIs to avoid unsafe raw pointer printing; watch conditional compilation (`WINE_NO_TRACE_MSGS`, `WINE_NO_DEBUG_MSGS`).

### `sources/gaming/wine/include/wine/dplaysp.h`
- Purpose: DirectPlay Service Provider interface and callback ABI definitions.
- Important symbols/configuration: `IID_IDirectPlaySP`; COM interface methods for address/player/message/SP data handling; version constants (`DPSP_DX*`); many callback data structs (`DPSP_*DATA`); function pointer typedefs for SP callbacks; `DPSP_SPCALLBACKS`, `SPINITDATA`, `LPDPSP_SPINIT`; exported `gdwDPlaySPRefCount`.
- Dependencies: `windef.h`, `winbase.h`, `winuser.h`, `dplay.h`, `dplobby.h`, COM macros.
- Integration role: Contract between DirectPlay core and transport SP DLLs (initialization, session messaging, lifecycle callbacks).
- Risks: Legacy API with many optional callbacks; struct/version mismatch can break SP loading; ownership/lifetime of message buffers and async IDs (`lpdwSPMsgID`) is easy to get wrong.
- Study notes: Verify required callbacks (`EnumSessions`, `Reply`, `Send`) are always set; confirm `dwSize/dwVersion` checks during init.

### `sources/gaming/wine/include/wine/epm.idl`
- Purpose: Endpoint Mapper (EPM) RPC interface IDL for endpoint registration/lookup.
- Important symbols/configuration: includes `dcetypes.idl`; cpp-quoted helpers `TowerExplode/TowerConstruct`; `interface epm` v3.0; `ept_entry_t`; context handle `ept_lookup_handle_t`; ops `ept_insert/delete/lookup/map/lookup_handle_free/inq_object/mgmt_delete`.
- Dependencies: DCE types (`twr_t`, `rpc_if_id_t`, `uuid_p_t`), RPC IDL attributes (`idempotent`, context handles).
- Integration role: Endpoint resolution service for RPC bindings in Wine’s RPC stack.
- Risks: Context-handle lifecycle leaks if `ept_lookup_handle_free` not paired; dynamic arrays with `size_is/length_is` sensitive to marshalling correctness.
- Study notes: Inspect server implementation for inquiry filtering semantics and annotation bounds (`ept_max_annotation_size`).

### `sources/gaming/wine/include/wine/exception.h`
- Purpose: Wine SEH abstraction for `__TRY/__EXCEPT/__FINALLY` across compilers and Winelib/native builds.
- Important symbols/configuration: optional `USE_COMPILER_EXCEPTIONS` passthrough; custom frame/jump-based machinery otherwise (`__WINE_FRAME`, `__wine_setjmpex`, handlers, macros for contextual filters/finally); frame stack ops `__wine_push_frame/__wine_pop_frame/__wine_get_frame` with i386 FS fast-path.
- Dependencies: `windef.h`, `winternl.h`, `rtlsupportapi.h`, `excpt.h`, TEB/NT_TIB internals.
- Integration role: Enables portable exception-style control flow consistent with Win32 SEH expectations in Wine code.
- Risks: Control-flow misuse is explicitly dangerous (`return/goto/longjmp` out of `__TRY`); arch-specific frame handling is fragile; mixing with compiler/native EH can misbehave.
- Study notes: Follow macro usage pattern exactly; verify handler/filter signatures; audit code paths for illegal exits inside `__TRY`.

### `sources/gaming/wine/include/wine/fil_data.idl`
- Purpose: IDL definition for `IAMFilterData` COM interface (DirectShow filter registration blob parsing/creation).
- Important symbols/configuration: `IAMFilterData` methods `ParseFilterData(BYTE*, ULONG, BYTE**)` and `CreateFilterData(REGFILTER2*, BYTE**, ULONG*)`.
- Dependencies: `unknwn.idl`, `strmif.idl` (`REGFILTER2`), COM marshalling.
- Integration role: Serialization/deserialization bridge between binary filter data and structured DirectShow registration info.
- Risks: Raw byte buffer ownership and allocation contract are critical; malformed input buffer handling required for robustness.
- Study notes: Check allocator/free conventions used by implementation and callers; fuzz parse path with invalid/truncated blobs.

### `sources/gaming/wine/include/wine/gdi_driver.h`
- Purpose: Major Unix-side internal interface for Wine GDI/user drivers, including DC operation vtables, surfaces, and user-driver hooks.
- Important symbols/configuration: `#error` guard for `WINE_UNIX_LIB`; core types (`PHYSDEV`, `gdi_dc_funcs`, `user_driver_funcs`); driver stack priority model + `push_dc_driver`; helper geometry structs (`window_rects`, `bitblt_coords`); client/window surface lifecycles and callbacks; display manager (`gdi_device_manager`); `WINE_GDI_DRIVER_VERSION 108`.
- Dependencies: broad Win32 internals (`ntuser.h`, `immdev.h`, `d3dkmthk.h`, etc.), pthread, Wine list/debug utilities.
- Integration role: Central extension seam for graphics/window-system backends (X11/Wayland/etc.), text/render ops, input/IME/cursor/clipboard/tray, display mode and OpenGL/Vulkan init.
- Risks: Very high ABI surface; version mismatch (`WINE_GDI_DRIVER_VERSION`) breaks driver compatibility; threading/locking around surfaces (`pthread_mutex_t`, refcounts) is delicate.
- Study notes: Treat function-table evolution as ABI event; map which backends implement which hooks; audit surface update/present paths for race conditions.

### `sources/gaming/wine/include/wine/glu.h`
- Purpose: GLU public header (mingw-w64 style) used by Wine, exposing GLU APIs, object types, callbacks, and constants.
- Important symbols/configuration: Unicode macro shim `gluErrorStringWIN`; full GLU API declarations (projection, quadrics, tessellation, NURBS, mipmaps); strict vs non-strict callback prototypes; extensive GLU enum/error constant set.
- Dependencies: `wine/wgl.h`, OpenGL types/calling conventions.
- Integration role: Compatibility layer for applications expecting classic GLU headers/APIs.
- Risks: Macro behavior differs by `UNICODE`/`WINE_NO_UNICODE_MACROS`; callback prototype strictness can cause mismatched function pointer warnings/errors.
- Study notes: Confirm linkage/exported symbol set in GLU DLL matches this header; check legacy aliases (`gluBeginPolygon`, `GLU_BEGIN` etc.) when troubleshooting old apps.

### `sources/gaming/wine/include/wine/hid.h`
- Purpose: Wine internal HID parser/preparsed-data structures and additional usage definitions.
- Important symbols/configuration: `hid_collection_node`, `hid_value_caps`, `hid_preparsed_data`; accessor macros (`HID_INPUT_VALUE_CAPS`, etc.); capability flags (`HID_VALUE_CAPS_*`); Wine-specific digitizer usages and large PID force-feedback usage list; `IOCTL_HID_GET_WINE_RAWINPUT_HANDLE`.
- Dependencies: `hidusage.h`, `ddk/hidpi.h`, Win32 base/NT types.
- Integration role: Core internal representation used by HID class/parsing/report logic and force-feedback usage interpretation.
- Risks: Binary layout-sensitive structs; many fields are undocumented/legacy (`unknown`, padding) and must stay ABI-compatible; parser bugs can corrupt report interpretation.
- Study notes: Cross-check usage constants with HID/PID specs when adding devices; validate report bit/byte offset calculations and range/array flag handling.

### `sources/gaming/wine/include/wine/http.h`
- Purpose: Internal ioctl contract for Wine HTTP.sys-like driver interactions.
- Important symbols/configuration: `IOCTL_HTTP_ADD_URL/REMOVE_URL/RECEIVE_REQUEST/SEND_RESPONSE/RECEIVE_BODY`; payload structs for URL registration, request receive, response send, body receive with user-buffer address fields.
- Dependencies: `windef.h`, system `http.h` (HTTP API types), `winioctl.h`.
- Integration role: User-mode to kernel/service boundary for HTTP listener/request queue emulation in Wine.
- Risks: Direct user address passing (`addr`) and variable/trailing buffer structs (`url[1]`, `buffer[1]`) demand strict validation; request/response ID matching must be exact.
- Study notes: Inspect handlers for bounds-checking and lifetime management around request IDs and body chunks; map `bits/flags` semantics to Windows behavior.

