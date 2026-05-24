# Research: sources/gaming/wine/dlls/sane.ds/capability.c

Source group: `group-019398-01ef4168a6c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/sane.ds/Makefile.in`
- **Purpose:** Build definition for Wine’s `sane.ds` TWAIN data source DLL plus Unix-side helper library.
- **Important symbols/config:** `MODULE = sane.ds`, `UNIXLIB = sane.so`, `IMPORTS` (comctl32/user32/gdi32/kernelbase), `UNIX_LIBS/CFLAGS` from `SANE_LIBS/SANE_CFLAGS`.
- **Dependencies:** Windows-side TWAIN/UI code and Unix-side SANE bridge (`unixlib.c`) linked together via Wine unixlib mechanism.
- **Integration role:** Declares all translation units that implement capability negotiation, control flow, image transfer, options, UI, and Unix bridge.
- **Risks:** Build/runtime behavior depends on external SANE headers/libs being present and ABI-compatible.

### `sources/gaming/wine/dlls/sane.ds/capability.c`
- **Purpose:** Implements TWAIN `DAT_CAPABILITY` behavior by mapping TWAIN capabilities to SANE options/state.
- **Important symbols/config:** Container helpers (`get_onevalue`, `set_onevalue[p]`, `msg_get_enum/range/array`), dispatcher `SANE_SaneCapability`, default init `SANE_SaneSetDefaults`, many `SANE_CAP*`/`SANE_ICAP*` handlers.
- **Dependencies:** `activeDS` global state, option helper layer (`sane_option_*`), Win32 global memory APIs (`GlobalAlloc/Lock/Unlock/Free`), locale (`GetLocaleInfoA`) for paper size defaulting.
- **Integration role:** Central capability negotiation layer used by control triplet handlers in `ds_ctrl.c`; controls scanner mode/resolution/area semantics before transfer starts.
- **Risks:** Partial/stubbed support (many `FIXME` paths), strict assumptions about SANE option names (`mode`, `source`, `batch-scan`, `resolution` variants), and some TWAIN values are accepted but ignored (e.g., compression/xfer mech flavor).
- **Study notes:** Good place to trace behavior differences across apps; check especially `ICAP_BITDEPTH`, `ICAP_SUPPORTEDSIZES`, and feeder/pixel-type string categorization logic for backend-specific mismatches.

### `sources/gaming/wine/dlls/sane.ds/ds_ctrl.c`
- **Purpose:** Implements TWAIN DG_CONTROL triplets (capabilities, events, pending transfers, UI enable/disable, status, setup mem xfer).
- **Important symbols/config:** State-gated handlers (`SANE_Capability*`, `SANE_ProcessEvent`, `SANE_PendingXfers*`, `SANE_EnableDSUserInterface`), condition code propagation via `activeDS.twCC`.
- **Dependencies:** TWAIN state machine in `activeDS.currentState`, capability layer (`SANE_SaneCapability`), scan lifecycle (`SANE_Start`, `SANE_Cancel`), UI helpers (`UI_*`, `DoScannerUI`).
- **Integration role:** Enforces TWAIN sequencing and bridges app requests into scanner lifecycle transitions.
- **Risks:** Strict state checks can break nonconforming apps; some DATs remain stubs (`DAT_XFERGROUP`), pending-xfer logic relies on feeder/start behavior and may vary by backend.
- **Study notes:** Sequence handling is the primary debugging axis when apps fail with `TWCC_SEQERROR`.

### `sources/gaming/wine/dlls/sane.ds/ds_image.c`
- **Purpose:** Implements DG_IMAGE triplets and scan transfer execution (mem/native).
- **Important symbols/config:** `SANE_Start` (state 6→7), `SANE_Cancel`, `SANE_ImageInfoGet`, `SANE_ImageLayoutGet/Set`, `SANE_ImageMemXferGet`, `SANE_ImageNativeXferGet`.
- **Dependencies:** SANE Unix calls (`start_device`, `read_data`, `get_params`, `cancel_device`), resource strings/dialog (`ScanningDialogBox`), Win32 DIB structures for native transfer.
- **Integration role:** Converts SANE frame stream into TWAIN image transport formats; updates progress UI and transfer status codes.
- **Risks:** Native transfer only supports limited formats/depths (8-bit RGB, 1/8-bit gray); large scans can trigger realloc paths; cancellation/error handling affects state rollback robustness.
- **Study notes:** Compare mem vs native transfer paths for app compatibility; native path does channel swap and bottom-up flip to satisfy TWAIN/consumer expectations.

### `sources/gaming/wine/dlls/sane.ds/options.c`
- **Purpose:** Thin abstraction over SANE option get/set/find and conversion helpers between SANE types and TWAIN-facing values.
- **Important symbols/config:** `sane_find_option`, typed getters/setters (`_int/_bool/_str/_fix32`), resolution helpers, scan-area helpers, unit conversion (`convert_sane_res_to_twain`, inverse).
- **Dependencies:** Unix bridge calls (`SANE_CALL`), option descriptor schema (`unixlib.h`), Win32 helpers (`MulDiv`, codepage conversions).
- **Integration role:** Shared utility layer used by capability/image/UI code to avoid direct repetitive SANE control handling.
- **Risks:** Assumes fixed option naming conventions; some unit/type mismatches degrade to `TWCC_BADCAP`; string buffer sizing is strict and can reject long options.
- **Study notes:** Start here when diagnosing capability failures tied to option lookup/type constraints.

### `sources/gaming/wine/dlls/sane.ds/resource.h`
- **Purpose:** Resource ID definitions for scanning dialog controls and localized strings.
- **Important symbols/config:** Dialog ID `IDD_SCANNING`, control IDs (`IDC_PROGRESS`, `IDC_RESOLUTION`, etc.), message string IDs (`IDS_NO_DOCS`, `IDS_JAMMED`, etc.).
- **Dependencies:** Referenced by `sane.rc`, `ds_image.c`, and `ui.c`.
- **Integration role:** Stable contract between compiled resources and runtime UI/status messaging.
- **Risks:** ID drift would break UI updates/string loads silently.

### `sources/gaming/wine/dlls/sane.ds/sane.ds.spec`
- **Purpose:** Wine export spec for DLL entrypoint.
- **Important symbols/config:** Exports `DS_Entry(ptr long long long ptr)` as stdcall.
- **Dependencies:** Must match TWAIN DSM invocation signature and implementation in `sane_main.c`.
- **Integration role:** Public ABI boundary for TWAIN apps calling into the data source.
- **Risks:** Signature mismatch would cause runtime call/stack corruption.

### `sources/gaming/wine/dlls/sane.ds/sane.rc`
- **Purpose:** Defines localizable strings and scanning progress dialog template.
- **Important symbols/config:** Unit context strings, scanner status strings, `IDD_SCANNING` layout with progress bar/cancel button.
- **Dependencies:** IDs from `resource.h`; runtime consumers in `ds_image.c`/`ui.c`.
- **Integration role:** User-facing diagnostics and progress UI during scan operations.
- **Risks:** Only English resources shown here; layout assumptions may be tight for translated longer strings.

### `sources/gaming/wine/dlls/sane.ds/sane_i.h`
- **Purpose:** Internal interface contract and global state definition for the module.
- **Important symbols/config:** `struct tagActiveDS` (TWAIN state, capabilities cache, UI/scanning flags, resolutions), prototypes for all triplet handlers/helpers, `TWCC_CHECKSTATUS`, `SANE_CALL`-consuming helpers.
- **Dependencies:** `twain.h`, `unixlib.h`, Win32 types.
- **Integration role:** Core shared header tying together control/image/UI/options/main layers.
- **Risks:** Large global mutable state (`activeDS`) increases coupling and reentrancy/thread-safety sensitivity.

### `sources/gaming/wine/dlls/sane.ds/sane_main.c`
- **Purpose:** Module entry, TWAIN `DS_Entry` dispatcher, DS open/close lifecycle, and app notification plumbing.
- **Important symbols/config:** `DllMain`, `activeDS` global, `SANE_SourceControlHandler`, `SANE_ImageGroupHandler`, `SANE_OpenDS`, `SANE_XferReady`, `SANE_Notify`.
- **Dependencies:** Unix bridge init/teardown (`__wine_init_unix_call`, `SANE_CALL`), control/image handler files, UI management.
- **Integration role:** Top-level protocol router from TWAIN DG/DAT/MSG to concrete handlers; initializes defaults and registry-backed option load sequence.
- **Risks:** Lifecycle correctness depends on DSM entrypoint acquisition and consistent state transitions; missing handler support returns `CAPUNSUPPORTED`/`CAPBADOPERATION`.
- **Study notes:** Primary file for protocol routing and startup defaults (including cached default resolutions).

### `sources/gaming/wine/dlls/sane.ds/ui.c`
- **Purpose:** Builds and manages scanner options property-sheet UI and progress dialog; persists option settings to registry.
- **Important symbols/config:** Dynamic dialog template builders (`create_item`, `create_options_page`), property sheet flow (`DoScannerUI`, `DialogProc`, `PropSheetProc`), progress window (`ScanningDialogBox`), persistence (`SANE_LoadOptions`, `save_option`).
- **Dependencies:** SANE option descriptors/values, Win32 common controls/property sheets/registry APIs, `activeDS` state.
- **Integration role:** Human-facing configuration layer; drives `SANE_XferReady` on Scan action and can disable UI during transfer.
- **Risks:** Complex dynamic template memory handling (malloc/realloc/manual alignment) is fragile; registry write/read types must match option constraints; backend-specific option sets can expose unhandled option kinds (`FIXME` branches).
- **Study notes:** Key file for UX issues, persisted settings bugs, and backend option rendering gaps.

### `sources/gaming/wine/dlls/sane.ds/unixlib.c`
- **Purpose:** Unix-side implementation of SANE operations exposed to Wine via unixlib call table.
- **Important symbols/config:** Device globals (`device_handle`, `device_started`, `device_list`), call implementations (`open_ds`, `start_device`, `read_data`, option descriptor/value ops), mapping helpers (`sane_status_to_twcc`, type/unit/constraint mapping), exported dispatch arrays (`__wine_unix_call_funcs`, wow64 variants).
- **Dependencies:** Native SANE API (`sane_*`, sane headers), Wine unixlib ABI (`WINE_UNIX_CALL`), NTSTATUS-based call interface.
- **Integration role:** Actual scanner I/O and option introspection backend behind all Windows-side TWAIN behavior.
- **Risks:** Global single-device state can limit concurrency; long-name shortening heuristic may confuse matching; status mapping compresses several SANE errors to generic TWAIN failures.
- **Study notes:** Best place to inspect hardware/backend interaction issues and 32/64-bit marshaling behavior.

### `sources/gaming/wine/dlls/sane.ds/unixlib.h`
- **Purpose:** Shared ABI contract between Windows-side `sane.ds` code and Unix-side `unixlib.c`.
- **Important symbols/config:** `frame_parameters`, `option_descriptor` schema, parameter structs for each unix call, function enum `sane_funcs`, `SANE_CALL` macro.
- **Dependencies:** Wine unixlib headers, `twain.h`, Win32 basic types.
- **Integration role:** Defines data marshalling layout and operation IDs used across module boundary.
- **Risks:** Any struct layout/type drift between caller and callee breaks cross-boundary calls (especially important for wow64 shims).

