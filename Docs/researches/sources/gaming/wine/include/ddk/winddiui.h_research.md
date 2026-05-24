# Research: sources/gaming/wine/include/ddk/winddiui.h

Source group: `group-019974-a6bb24b5d8b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/include/ddk/wdm.h`

- **Purpose:** Core Wine DDK/WDM compatibility header that mirrors large parts of Windows kernel-driver ABI: object layouts, IRP flow, memory descriptors, sync primitives, and kernel/zw API declarations.
- **Important symbols/configuration:** `PAGE_SIZE`/`PAGE_SHIFT` hardcoded to 4KB; IRP major/minor codes (`IRP_MJ_*`, `IRP_MN_*`); object structs (`DEVICE_OBJECT`, `DRIVER_OBJECT`, `IRP`, `IO_STACK_LOCATION`, `MDL`, `FILE_OBJECT`, `ERESOURCE`, `KUSER_SHARED_DATA`); helper macros/inlines like `IoGetCurrentIrpStackLocation`, `IoSetCompletionRoutine`, `MmInitializeMdl`, `MmGetSystemAddressForMdlSafe`.
- **Dependencies:** Includes `ntstatus.h`, `devpropdef.h`; relies heavily on foundational NT/WIN types/macros (`LIST_ENTRY`, `UNICODE_STRING`, `GUID`, `SECURITY_DESCRIPTOR`, `INTERLOCKED` ops, etc.) from surrounding Wine headers.
- **Integration role:** Shared contract layer for Wine components implementing/consuming kernel-style driver interfaces (I/O manager patterns, memory manager patterns, object manager calls, Zw syscall-style entry points).
- **Risks:** ABI/layout sensitivity across 32/64-bit and packing branches; fixed 4KB page assumption can diverge from real environments; massive API surface may include partial/stubbed behavior; `NONAMELESS*` macro branches can cause field-access mismatches if compile flags differ.
- **Study notes:** Treat this as ABI-definition source, not behavior source. Follow into implementation files for `Ex*`, `Io*`, `Ke*`, `Mm*`, `Ob*`, `Zw*` semantics and check version-specific struct parity against current WDK docs.

### FILE: `sources/gaming/wine/include/ddk/winddi.h`

- **Purpose:** Minimal GDI DDI header focused on font metric representation for display/print drivers.
- **Important symbols/configuration:** Font selection bit flags (`FM_SEL_*`); `IFIMETRICS` structure with string offsets, typographic metrics, charset/weight metadata, panose info, and `_WIN64` alignment field.
- **Dependencies:** Uses graphics/text types (`POINTL`, `RECTL`, `PANOSE`, `WCHAR`, integral Win types) expected from broader Win32/GDI include stack.
- **Integration role:** ABI structure consumed by driver/font code that exchanges IFI metrics with GDI subsystems.
- **Risks:** Struct layout correctness is critical; offset fields (`PTRDIFF dp...`) are easy to misuse; header is intentionally narrow and not a full DDI surface.
- **Study notes:** Validate producer/consumer code that fills `IFIMETRICS` offsets and size fields (`cjThis`, `cjIfiExtra`) before debugging font metadata issues.

### FILE: `sources/gaming/wine/include/ddk/winddiui.h`

- **Purpose:** Declares print-driver UI callback entry points and event constants for driver/printer lifecycle notifications.
- **Important symbols/configuration:** `DRIVER_EVENT_*`, `PRINTER_EVENT_*`, `PRINTER_EVENT_FLAG_NO_UI`; prototypes: `DrvDeviceCapabilities`, `DrvDriverEvent`, `DrvPrinterEvent`.
- **Dependencies:** Includes `ddk/compstui.h`; depends on print/GDI types like `DEVMODEW`, `HANDLE`, `LPBYTE`.
- **Integration role:** Interface boundary for spooler/UI pipeline invoking driver-provided UI/event handlers.
- **Risks:** Event handling is contract-sensitive; similar numeric values across driver/printer event domains can be misread if context is lost.
- **Study notes:** Map each event constant to caller paths in spooler/print UI code to confirm expected sequencing and UI-suppression behavior (`NO_UI` flag).

### FILE: `sources/gaming/wine/include/ddk/winsplp.h`

- **Purpose:** Large spooler/provider contract header defining print providers, monitors, processor interfaces, notification helpers, and related initialization APIs.
- **Important symbols/configuration:** Router status constants (`ROUTER_*`); key vtable structs `MONITOR`, `MONITOR2`, `MONITORREG`, `MONITORINIT`, `MONITORUI`, `PRINTPROVIDOR` (intentional spelling), `SPLCLIENT_INFO_1`; many exported helper APIs for notification, security token handling, and monitor/provider initialization.
- **Dependencies:** Requires broad Winspool ecosystem types (`PRINTER_NOTIFY`, `BIDI_*`, `DEVMODEW`, registry/security types, spooler handles/events).
- **Integration role:** Primary extension surface for print stack pluggability: print providers, port/language monitors, print processors, and spooler/router callback flow.
- **Risks:** Very high ABI fragility due to large ordered function-pointer tables; warning in file notes many `BOOL`-typed callbacks actually return `ROUTER_*`; mixing MONITOR vs MONITOR2 semantics can break compatibility.
- **Study notes:** When tracing print behavior, start by identifying which vtable version is instantiated and verify callback return conventions expected by router/spooler.

### FILE: `sources/gaming/wine/include/ddk/wsk.h`

- **Purpose:** Wine definition of Windows Kernel Sockets (WSK) API contracts for kernel-mode network clients/providers.
- **Important symbols/configuration:** Version macro `MAKE_WSK_VERSION`; socket type flags (`WSK_FLAG_*`); client/provider dispatch tables (`WSK_PROVIDER_DISPATCH`, `WSK_PROVIDER_*_DISPATCH`, `WSK_CLIENT_*_DISPATCH`); buffer indication structs (`WSK_BUF`, `WSK_DATA_INDICATION`, `WSK_DATAGRAM_INDICATION`); lifecycle APIs `WskRegister`, `WskCaptureProviderNPI`, `WskReleaseProviderNPI`, `WskDeregister`.
- **Dependencies:** Includes `winsock2.h`, `mswsock.h`; also depends on kernel I/O types (`PMDL`, `IRP`, `PEPROCESS`, `PETHREAD`, `KSPIN_LOCK`) from DDK headers.
- **Integration role:** Contract layer for kernel networking modules to open/bind/connect/send/receive via dispatch-table indirection and IRP-based async completion.
- **Risks:** Async IRP ownership/completion errors are likely failure points; dispatch pointer type must match socket class; undocumented placeholders (`PFN_WSK_SEND_EX`, `PFN_WSK_RECEIVE_EX`) are intentionally opaque.
- **Study notes:** Track call flow as: register client NPI -> capture provider NPI -> create socket -> invoke class-specific dispatch -> release/deregister; verify timeout semantics (`WSK_NO_WAIT`, `WSK_INFINITE_WAIT`) in caller code.

