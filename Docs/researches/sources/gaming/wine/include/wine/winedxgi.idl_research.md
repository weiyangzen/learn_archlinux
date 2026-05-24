# Research: sources/gaming/wine/include/wine/winedxgi.idl

Source group: `group-020002-069d8838ba57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/wine/winbase16.h`
- **Purpose:** Core Win16/WOW compatibility header for Wine kernel/base layer: 16-bit task/process data layouts, NE-format constants, relay stack frames, and large sets of Win16 API prototypes.
- **Important symbols/config:** `PDB16`, `TDB`, `STACK32FRAME`, `STACK16FRAME`, `SEGINFO`, `LOADPARAMS16`, `OSVERSIONINFO16`; NE flags (`NE_FFLAGS_*`, `NE_SEGFLAGS_*`); `Get/SetProcessDword` offsets (`GPD_*`); task flags (`TDBF_*`); current-stack macros (`CURRENT_STACK16`, `CURRENT_DS/SS/SP`).
- **Dependencies:** Includes Win32 NT headers plus `wine/windef16.h`; uses `NtCurrentTeb()->SystemReserved1` and 16-bit handle/pointer aliases.
- **Integration role:** ABI contract between Wine’s 16-bit kernel emulation, loader, thunk/relay machinery, scheduler/tasking, and legacy Win16 app APIs.
- **Risks:** Struct packing/offset stability is critical (`#pragma pack(push,1)` and comments explicitly require fixed offsets); bitness bridge (`SEGPTR`, selector math) is fragile; many undocumented/internal APIs increase maintenance risk.
- **Study notes:** Treat as authoritative layout map for Win16 internals in Wine. When debugging thunk issues, start from `STACK16FRAME/STACK32FRAME` and `TDB` fields.

### FILE: `sources/gaming/wine/include/wine/windef16.h`
- **Purpose:** Fundamental 16-bit type system and callback typedefs used across Win16-facing Wine headers.
- **Important symbols/config:** `BOOL16`, `SEGPTR`, `HANDLE16` families via `DECLARE_HANDLE16`; segmented-pointer helpers `MAKESEGPTR`, `SELECTOROF`, `OFFSETOF`; varargs helpers `VA_ARG16`; core structs `SIZE16`, `POINT16`, `RECT16`; callback types like `WNDPROC16`, `DLGPROC16`, `FARPROC16`.
- **Dependencies:** Built atop `windef.h` and `winbase.h`; consumed by nearly all other `*16.h` headers.
- **Integration role:** Canonical compatibility layer ensuring consistent 16-bit ABI types and callback signatures across USER/GDI/KERNEL/network subsystems.
- **Risks:** Any mismatch between these typedefs and call sites causes hard-to-debug stack/calling-convention corruption.
- **Study notes:** This is the root header to understand before reading other Win16 interfaces.

### FILE: `sources/gaming/wine/include/wine/winebth.h`
- **Purpose:** Wine-specific Bluetooth kernel/user boundary definitions (IOCTLs + payload structs) for `winebth.sys`.
- **Important symbols/config:** `IOCTL_WINEBTH_*` control codes for radio flags/discovery/auth/GATT; event GUID `GUID_WINEBTH_AUTHENTICATION_REQUEST`; device path `WINEBTH_AUTH_DEVICE_PATH`; packed request/response structs for auth and LE GATT queries.
- **Dependencies:** Requires Bluetooth/DDK-style types (`BTH_*`, `BLUETOOTH_AUTHENTICATION_METHOD`, `CTL_CODE`, `DEFINE_GUID`) from external Windows Bluetooth headers.
- **Integration role:** Defines binary protocol for Wine Bluetooth service/driver interaction, including async auth event routing and LE enumeration/read operations.
- **Risks:** Bitfields in packed structs can be compiler/ABI-sensitive; typoed API names (e.g., `CHARACTERISITIC`) lock in ABI spelling; flexible-array patterns require strict buffer sizing.
- **Study notes:** Validate caller/driver agreement on buffer layout and sizes first when debugging BT failures.

### FILE: `sources/gaming/wine/include/wine/wined3d.h`
- **Purpose:** Main public API/ABI header for WineD3D: enums, caps/flags, resource/state descriptors, object lifecycle APIs, and device/context operations.
- **Important symbols/config:** Massive enum/flag surface (`wined3d_format_id`, render/sampler/texture states, bind/map/usage flags, caps bits); core descriptors (`wined3d_resource_desc`, `wined3d_swapchain_desc`, state desc structs); object APIs (`*_create`, `*_incref/decref`, `*_set/get_*`).
- **Dependencies:** Standard C (`stdbool.h`, `stdint.h`), Wine list utilities (`wine/list.h`), Windows COM/GDI/DDraw/DX-style base types.
- **Integration role:** Contract between higher Direct3D/DXGI layers and backend renderer implementations (Vulkan/OpenGL/No3D), including resource management, command submission, and presentation.
- **Risks:** Very high ABI sensitivity (enum values mirror D3D semantics), large surface for behavioral drift, reference-count misuse risks, and compatibility burdens across many D3D generations.
- **Study notes:** Start by mapping object families (`device`, `context`, `resource`, `view`, `stateblock`) and descriptor->create->bind lifecycles; inline helpers (`private_store`, `streaming_buffer`, bit ops) show common internal patterns.

### FILE: `sources/gaming/wine/include/wine/winedmo.h`
- **Purpose:** Thin Wine demuxer/media transform interface for stream-based decode/demux operations.
- **Important symbols/config:** `union winedmo_format` (audio/video format union), callback-based `winedmo_stream` (`p_seek`, `p_read`), opaque `winedmo_demuxer` handle wrapper, and C APIs for create/read/seek/query stream metadata/type.
- **Dependencies:** NT status/types (`winternl.h`), Media Foundation (`mfapi.h`), base Win headers.
- **Integration role:** Bridges Wine media pipeline to demux implementations using generic stream callbacks instead of fixed file I/O.
- **Risks:** Opaque handle API requires strict lifetime control; caller-owned buffers and size in/out parameters are easy misuse points.
- **Study notes:** Focus on call sequence: `check/create` -> stream info/type queries -> `read/seek` -> `destroy`.

### FILE: `sources/gaming/wine/include/wine/winedxgi.idl`
- **Purpose:** Wine-private DXGI COM interfaces extending standard DXGI for WineD3D integration.
- **Important symbols/config:** `IWineDXGISwapChainFactory`, `IWineDXGIDevice`, `IWineDXGIDeviceParent`, `IWineDXGIAdapter`, `IWineDXGIFactory`; struct `wine_dxgi_adapter_info`.
- **Dependencies:** Imports `dxgi1_6.idl`; references internal `wined3d_*` pointers in method signatures.
- **Integration role:** Internal bridge layer allowing DXGI objects to create/wrap WineD3D resources/swapchains and expose adapter UUID/LUID identity.
- **Risks:** COM ABI/version stability is critical; `local` interfaces imply in-process usage assumptions; leaking internal pointers across boundaries can couple components tightly.
- **Study notes:** Useful for understanding DXGI<->WineD3D ownership and wrapper creation paths.

### FILE: `sources/gaming/wine/include/wine/wingdi16.h`
- **Purpose:** Win16 GDI compatibility header with 16-bit structure definitions and broad GDI API prototype coverage.
- **Important symbols/config:** 16-bit graphics/font/print structs (`BITMAP16`, `LOGFONT16`, `TEXTMETRIC16`, `DOCINFO16`, etc.), callback typedefs, and extensive `*16` GDI function declarations.
- **Dependencies:** `wingdi.h` plus `wine/winbase16.h`; relies heavily on `HANDLE16`/`SEGPTR` model and packed structs.
- **Integration role:** ABI bridge for legacy graphics, text, metafile, palette, region, and printing behavior in Win16 apps.
- **Risks:** Packed legacy struct layouts and mixed pointer models are brittle; many printer/spool and metafile interfaces can expose undefined behavior from malformed inputs.
- **Study notes:** Use this as signature/layout reference; implementation behavior likely lives in USER/GDI thunk layers.

### FILE: `sources/gaming/wine/include/wine/winnet16.h`
- **Purpose:** Win16 network service API definitions (connections, printing queues/jobs, capabilities, admin/error interfaces).
- **Important symbols/config:** Queue/job structs (`QUEUESTRUCT16`, `JOBSTRUCT16`), status/capability flags (`WNNC16_*`, `WN16_*`, `WNPRJ_*`), and `WNet*16` function prototypes.
- **Dependencies:** `windef.h` and `wine/windef16.h`.
- **Integration role:** Legacy Windows networking API surface for 16-bit applications, especially print queue/job workflows and provider capability discovery.
- **Risks:** String/buffer pointer APIs with 16-bit types are easy to misuse; many constants reflect legacy provider models that may not map cleanly to modern backends.
- **Study notes:** Separate concerns by domain: print job control, drive/share connections, provider capability matrix, and error retrieval.

### FILE: `sources/gaming/wine/include/wine/winuser16.h`
- **Purpose:** Large Win16 USER subsystem compatibility header: messages, structs, constants, and GUI/input/menu/dialog/window API prototypes.
- **Important symbols/config:** Core 16-bit USER structs (`WNDCLASS16`, `MSG16`, `CREATESTRUCT16`, `PAINTSTRUCT16`, hook/item structs), many Win16 control message constants (`LB_*16`, `CB_*16`, `EM_*16`, etc.), and comprehensive `*16` USER API declarations.
- **Dependencies:** Includes `wine/wingdi16.h` and `winuser.h`; depends on Win16 callback/types from `windef16.h` transitively.
- **Integration role:** Primary ABI surface for Win16 windowing/event loop/control interactions and glue to GDI/network/hooks/clipboard/timers.
- **Risks:** Extremely broad legacy API area; message-number compatibility and struct packing are critical; mixed 16/32 message helper structs (`MSG32_16`) indicate thunk complexity.
- **Study notes:** For targeted debugging, cluster by subsystem (message pump, window lifecycle, menu/controls, hooks, comm APIs) instead of scanning alphabetically.

