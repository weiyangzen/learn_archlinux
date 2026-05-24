# Research: sources/gaming/wine/include/combaseapi.h

Source group: `group-019915-19dcfb39c248`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/codecapi.h`
- **Purpose:** Declares Media Foundation/Codec API constants used to configure/query audio-video encoders and decoders in a Windows-compatible way.
- **Important symbols/config:**
  - Enums for H.264 profile/level and encoder behavior (`eAVEncH264VProfile`, `eAVEncH264VLevel`, rate control, chroma/color, scan type, content type).
  - Large set of `DEFINE_GUID(...)` property keys (codec type, format constraints, bitrate/buffer/quality controls, H.264 knobs, video stats, frame metadata, ROI/LTR/temporal layers, etc.).
- **Dependencies:** Requires GUID/COM macro infrastructure (`DEFINE_GUID`) from core Windows/Wine headers.
- **Integration role:** Central key registry for property bags and `ICodecAPI`-style interfaces; producers/consumers must agree on exact GUIDs and enum values.
- **Risks:** Numeric compatibility is strict; alias values (e.g., `Simple`/`Base` both `66`) and many similarly named GUIDs are easy to misuse.
- **Study notes:** Best read as a taxonomy: codec identity GUIDs, generic encoding controls, then codec/video-specific controls and stats.

## `sources/gaming/wine/include/colinf.idl`
- **Purpose:** OLE DB `IColumnsInfo` interface definition for exposing column metadata and column-ID mapping.
- **Important symbols/config:**
  - `IColumnsInfo` UUID `0c733a11-2a1c-11ce-ade5-00aa0044773d`.
  - Methods: `GetColumnInfo`, `MapColumnIDs` plus marshaling counterparts `RemoteGetColumnInfo`, `RemoteMapColumnIDs`.
  - Uses `[local]` + `[call_as]` split for in-proc vs RPC signatures.
- **Dependencies:** `IUnknown`, OLE DB types (`DBORDINAL`, `DBCOLUMNINFO`, `DBID`, `DBLENGTH`, `DBBYTEOFFSET`), `IErrorInfo`.
- **Integration role:** Provider metadata surface used by consumers before binding/accessing rowsets.
- **Risks:** Buffer ownership/sizing contracts are subtle (`size_is`, in/out counts, string buffer lengths) and error-prone across RPC boundaries.
- **Study notes:** Compare local and remote signatures to understand Wine’s COM proxy/stub marshaling model.

## `sources/gaming/wine/include/colordlg.h`
- **Purpose:** Resource/control ID constants for the common Color dialog.
- **Important symbols/config:**
  - Dialog control IDs (`COLOR_HUE`, `COLOR_RED`, `COLOR_CUSTOM1`, accelerators, etc.).
  - Fixed palette constants: `NUM_BASIC_COLORS` (48), `NUM_CUSTOM_COLORS` (16).
- **Dependencies:** None beyond preprocessor inclusion.
- **Integration role:** Shared numeric contract between dialog template/resources and implementation logic.
- **Risks:** ID collisions or changed numeric values break message routing/control lookup.
- **Study notes:** Pure UI-resource mapping header; no behavior logic.

## `sources/gaming/wine/include/colrst.idl`
- **Purpose:** OLE DB `IColumnsRowset` interface for discovering available columns and materializing a columns rowset.
- **Important symbols/config:**
  - `IColumnsRowset` UUID `0c733a10-2a1c-11ce-ade5-00aa0044773d`.
  - Methods: `GetAvailableColumns`, `GetColumnsRowset` and remote `call_as` variants.
- **Dependencies:** `IUnknown`, `DBID`, `DBPROPSET`, `DBPROPSTATUS`, `REFIID`, `IErrorInfo`.
- **Integration role:** Bridges metadata discovery into rowset creation with requested property sets.
- **Risks:** RPC signatures are complex; notable apparent typo `DBPROPSET * roperty_sets` in remote method can be a portability/codegen hazard.
- **Study notes:** Focus on how property negotiation is represented (`property_cnt`, `property_sets`, `prop_status`).

## `sources/gaming/wine/include/combaseapi.h`
- **Purpose:** Base COM API declarations not in legacy `objbase`, aligned with newer Windows COM base usage.
- **Important symbols/config:**
  - `CLSCTX_ALL/INPROC/SERVER` convenience aggregates.
  - `ServerInformation` struct for decoded proxy metadata.
  - `AgileReferenceOptions` and `RoGetAgileReference`.
  - APIs: `CoDecodeProxy`, `CoRegisterActivationFilter`, `RoGetAgileReference`.
  - C++ helper macro `IID_PPV_ARGS`.
- **Dependencies:** RPC headers, `objidlbase.h`, `guiddef.h`, `cguid.h`.
- **Integration role:** Shared declarations for COM activation/proxy introspection and agile references across runtime components.
- **Risks:** ABI-sensitive structs/macros and C/C++ dual-mode behavior; wrong include order or `INITGUID` usage can cause symbol/link issues.
- **Study notes:** Key modern COM interop header; pairs low-level COM with WinRT agile reference path.

## `sources/gaming/wine/include/comcat.idl`
- **Purpose:** COM Component Categories interfaces and category GUID declarations.
- **Important symbols/config:**
  - Types: `CATID`, `REFCATID`, `CATEGORYINFO`.
  - Interfaces: `IEnumGUID`/aliases, `IEnumCATEGORYINFO`, `ICatInformation`, `ICatRegister`.
  - Many predefined `CATID_*` GUIDs and `CLSID_StdComponentCategoriesMgr`.
- **Dependencies:** `unknwn.idl`, COM base types, marshaling attributes.
- **Integration role:** Enables querying/registering class-category relationships used by COM discovery and tooling.
- **Risks:** Remote/local method pairings require strict marshaling compatibility; category registration consistency is critical.
- **Study notes:** Distinguish read path (`ICatInformation`) vs write path (`ICatRegister`).

## `sources/gaming/wine/include/commctrl.h`
- **Purpose:** Primary Win32 Common Controls API surface (controls, messages, notifications, structs, helper macros, exported functions).
- **Important symbols/config:**
  - Initialization APIs: `InitCommonControls`, `InitCommonControlsEx`, language/icon helpers.
  - Global message families (`CCM_*`, `NM_*`) and callback sentinels (`LPSTR_TEXTCALLBACK`, `I_IMAGECALLBACK`).
  - Massive per-control contracts: status bar, header, toolbar, tooltip, treeview, listview, tab, rebar, trackbar, pager, month calendar, datetime picker, etc.
  - Utility APIs (`ImageList_*`, `DPA_*`, `DSA_*`, subclassing helpers, task dialog).
  - ANSI/Unicode duality via `A/W` aliases and `WINELIB_NAME_AW`.
- **Dependencies:** Includes `prsht.h` and `commctrl.rh`; relies on core Win32/GDI/COM types/macros.
- **Integration role:** Central compatibility header for user32/comctl32-facing UI code; defines both compile-time constants and call/message wrappers.
- **Risks:** High surface-area for subtle compatibility bugs:
  - Packing/versioned struct size expectations (`*_V1_SIZE`, etc.).
  - `A/W` mismatches.
  - Message ID or style flag collisions.
  - Macro side effects/casts in `SNDMSG` wrappers.
- **Study notes:** Navigate by control family and message prefix (`TVM_`, `LVM_`, `TBM_`, etc.); treat as ABI contract, not implementation.

## `sources/gaming/wine/include/commctrl.rh`
- **Purpose:** Resource-style/style-flag constants shared by common controls (often included by `commctrl.h`).
- **Important symbols/config:**
  - `__MSABI_LONG` macro for LP64/LLP64 numeric literal compatibility.
  - Style bitfields for header, rebar, tooltip, statusbar, toolbar/trackbar, updown, progress, listview, treeview, tab, animate, monthcal, datetime, pager, native font controls.
- **Dependencies:** Preprocessor-only; consumed by C headers/resources.
- **Integration role:** Normalizes control style constants across toolchains/platform ABIs in Wine.
- **Risks:** Wrong literal width/sign can break cross-compiler ABI; style-bit overlap requires careful per-control usage.
- **Study notes:** This file is the style-constant backbone; functional messages/structs live in `commctrl.h`.

