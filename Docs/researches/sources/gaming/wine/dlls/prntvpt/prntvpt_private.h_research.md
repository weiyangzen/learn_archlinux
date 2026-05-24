# Research: sources/gaming/wine/dlls/prntvpt/prntvpt_private.h

Source group: `group-019331-6567848da2ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/prntvpt/Makefile.in`
- **Purpose**: Build definition for Wine’s `prntvpt.dll` (Print Ticket Services Module).
- **Important symbols/configuration**:
  - `MODULE = prntvpt.dll`
  - `IMPORTLIB = prntvpt`
  - `IMPORTS = gdi32 winspool ole32 oleaut32`
  - `SOURCES = main.c ticket.c`
  - Version metadata set to Windows-like `10,0,19041,3636`.
- **Dependencies**: GDI/printing APIs (`gdi32`, `winspool`) plus COM/OLE automation (`ole32`, `oleaut32`) for XML DOM and stream handling.
- **Integration role**: Wires two compilation units into one DLL exporting PrintTicket APIs declared in `.spec`.
- **Risks**: Build-time deps imply runtime COM/XML availability expectations; missing/partial implementation is not visible here but is implied by source split and spec stubs.
- **Study notes**: Use this file to confirm module boundaries and external DLL contracts before tracing behavior in C files.

## FILE: `sources/gaming/wine/dlls/prntvpt/main.c`
- **Purpose**: Provider/session lifecycle layer for PrintTicket operations.
- **Important symbols/configuration**:
  - `struct prn_provider` usage via `HPTPROVIDER` opaque handle.
  - Exported entrypoints implemented here: `PTReleaseMemory`, `PTQuerySchemaVersionSupport` (stub), `PTOpenProvider`, `PTOpenProviderEx`, `PTCloseProvider`.
  - Thread-affinity validation enforced through `is_valid_provider()`.
- **Dependencies**:
  - `winspool` for `OpenPrinterW`, `ClosePrinter`.
  - Win32 threading (`GetCurrentThreadId`) and memory allocation.
  - Shared private header `prntvpt_private.h`.
- **Integration role**: Creates/owns provider context (`name`, `hprn`, owner thread) consumed by conversion/capabilities code in `ticket.c`.
- **Risks**:
  - `PTQuerySchemaVersionSupport` is `E_NOTIMPL`.
  - Handle validity is thread-based; cross-thread use of provider returns `E_HANDLE`/`E_INVALIDARG`.
  - `wcsdup(printer)` assumes non-null printer string path works upstream.
- **Study notes**: Treat this as the gatekeeper; most functional APIs in `ticket.c` depend on a provider opened here.

## FILE: `sources/gaming/wine/dlls/prntvpt/prntvpt.spec`
- **Purpose**: Export table and calling-convention map for `prntvpt.dll`.
- **Important symbols/configuration**:
  - Core exports mapped to implementations: `PTOpenProvider*`, `PTCloseProvider`, `PTConvert*`, `PTMergeAndValidatePrintTicket`, `PTGetPrintCapabilities`, `PTReleaseMemory`.
  - Thunk aliases: `BindPTProviderThunk -> PTOpenProviderEx`, `UnbindPTProviderThunk -> PTCloseProvider`, `*Thunk2` variants.
  - Numerous `@ stub` entries remain unimplemented (`DllGetClassObject`, older thunk names, schema/capability helpers).
- **Dependencies**: ABI contract with Windows callers; stdcall signatures define marshaling expectations.
- **Integration role**: Public surface definition tying consumer-facing API names to Wine C symbols.
- **Risks**:
  - Stubbed exports can break apps expecting fuller Windows behavior.
  - Thunk compatibility depends on exact parameter/layout matching.
- **Study notes**: Use this file first to identify supported vs unsupported API coverage.

## FILE: `sources/gaming/wine/dlls/prntvpt/prntvpt_private.h`
- **Purpose**: Internal provider state definition and validity helper.
- **Important symbols/configuration**:
  - `struct prn_provider { DWORD owner; WCHAR *name; HANDLE hprn; }`
  - `is_valid_provider()` checks non-null and owner thread id equality.
- **Dependencies**: Win32 thread ID API and shared `HPTPROVIDER` type assumptions.
- **Integration role**: Shared contract between lifecycle (`main.c`) and operation logic (`ticket.c`).
- **Risks**:
  - No structural cookie/magic; validity relies only on pointer + thread id.
  - Thread-affinity may be stricter than some app usage patterns.
- **Study notes**: Central to understanding why many APIs reject seemingly valid handles across thread boundaries.

## FILE: `sources/gaming/wine/dlls/prntvpt/ticket.c`
- **Purpose**: Main implementation of PrintTicket parsing, DEVMODE conversion, merge/validate, and print capabilities generation.
- **Important symbols/configuration**:
  - Internal model: `struct ticket` with `job/document/page` substructures.
  - Mapping table `psk_media[]` bridges Print Schema media names and `DMPAPER_*`.
  - XML validation/parsing: `verify_ticket`, `set_SelectionNamespaces`, `read_*` functions.
  - Conversion APIs: `PTConvertPrintTicketToDevMode`, `PTConvertDevModeToPrintTicket`, thunk2 byte-buffer wrappers.
  - Merge API: `PTMergeAndValidatePrintTicket` overlays base then delta into one ticket.
  - Capabilities API: `PTGetPrintCapabilities`, `write_print_capabilities`, multiple `write_*_caps`.
- **Dependencies**:
  - COM/MSXML (`IXMLDOMDocument*`, `CLSID_DOMDocument*`, `Variant*`, `BSTR`).
  - Printing/GDI (`GetPrinterW`, `IsValidDevmodeW`, `DeviceCapabilitiesW`, `CreateDCW`, `GetDeviceCaps`).
  - Provider state (`prn_provider`) from private header.
- **Integration role**:
  - Consumes provider/printer context to initialize defaults from printer DEVMODE.
  - Translates between XML PrintTicket schema and Win32 `DEVMODEW`.
  - Exposes capabilities XML based on device capabilities and parsed ticket orientation.
- **Risks**:
  - Capability writers are partially stubbed (`FIXME` in output color/scaling/resolution/orientation/collate/input bin/copies paths), so generated capabilities are incomplete.
  - Limited schema coverage and hardcoded mappings; unknown values often degrade to defaults with `FIXME`.
  - `verify_ticket` is structural/lightweight, not full schema validation.
  - Potential unit confusion in DEVMODE conversions (`dmPaperWidth/Length` vs ticket width/height fields) warrants careful regression testing.
  - Error output `BSTR *error` parameters are mostly ignored.
- **Study notes**:
  - High-value trace points: `TRACE` logs in `read_*`, `dump_devmode`, and capability generation.
  - For behavior analysis, follow data flow: `initialize_ticket` -> parse/overlay -> `ticket_to_devmode` or `write_ticket`.
  - Prioritize tests around scope handling (`kPTPageScope`, `kPTDocumentScope`, `kPTJobScope`) and thunk2 memory ownership (`CoTaskMemAlloc` + `PTReleaseMemory`).

