# Research: sources/gaming/wine/dlls/cryptui/smallicons.bmp

Source group: `group-018587-a4a311d07c97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/cryptui/main.c`

- **Purpose**
  - Main implementation of Wine’s `cryptui` DLL UI layer: certificate manager, certificate viewer/property sheets, store picker, certificate selector, and import/export wizards.
  - Exposes key entry points like `CryptUIDlgCertMgr`, `CryptUIDlgViewCertificateW/A`, `CryptUIDlgSelectStoreW/A`, `CryptUIDlgSelectCertificateW/A`, `CryptUIWizImport`, `CryptUIWizExport`, `CryptUIDlgViewContext`.

- **Important symbols/config**
  - Global: `hInstance` set in `DllMain` and reused for resources/dialogs/bitmaps.
  - Core UI data structs: `CertMgrData`, `detail_data`, `hierarchy_data`, `ImportWizData`, `ExportWizData`, `SelectCertData`.
  - Registry-backed purpose filter: `HKCU\Software\Microsoft\Cryptography\UI\Certmgr\Purpose` (`get_cert_mgr_usages`, `save_cert_mgr_usages`).
  - OID handling: `WTHelperGetKnownUsages`, `CryptFindOIDInfo`, local `oidMap` + binary search `findSupportedOID`.
  - Resource-driven UI: many `IDD_*`, `IDS_*`, `IDB_*` values; heavy use of list view/tab/tree/property sheet controls.

- **Dependencies**
  - Win32 UI: `comctl32`-style controls (ListView/TreeView/Tab/PropertySheet), dialogs, common file dialogs.
  - Crypto stack: `crypt32`/`wintrust` APIs (`Cert*`, `CryptQueryObject`, `CryptFormatObject`, `WinVerifyTrust`, `WTHelper*`, `PFXExportCertStore`).
  - Rich text/OLE and links: RichEdit streaming/OLE embedding (`riched20`), `HlinkSimpleNavigateToString`.
  - Registry and localization/date APIs.

- **Integration role**
  - Acts as the UI orchestration layer on top of CryptoAPI/WinTrust objects and store handles.
  - Bridges ANSI/Wide variants by converting incoming strings/pages (`*A` wrappers call `*W` forms).
  - Provides end-user workflows (inspect, filter, edit cert properties, choose store, import/export content) while preserving Wine/Windows API behavior and flags.

- **Risks / notable gaps**
  - Many manual allocations and ownership transfers across dialogs/list items; high leak/double-free risk if paths diverge.
  - Several explicit `FIXME`s: non-modal certificate view in places, no sort direction toggle, incomplete location column behavior, ignored extra prop pages in `CryptUIDlgViewCertificateA`, unimplemented APIs (`CryptUIDlgViewSignerInfoA`, `CryptUIWizDigitalSign`).
  - Content-type display path uses `CERT_QUERY_CONTENT_FLAG_PFX` in a `contentType` switch, which is easy to mismatch with non-flag `CERT_QUERY_CONTENT_*` values.
  - Mixed ANSI/Unicode conversion and string-length handling requires careful auditing.

- **Study notes**
  - Read in workflow slices: (1) Cert Manager (`cert_mgr_*`), (2) View Certificate pages (`general/detail/hierarchy`), (3) Import wizard, (4) Export wizard, (5) Select Store/Select Certificate.
  - Track lifetime of `PCCERT_CONTEXT` stored in list/tree `lParam`; many paths duplicate/free contexts explicitly.
  - Resource IDs and bitmap strips are essential to understand visual states/icons.

## `sources/gaming/wine/dlls/cryptui/smallicons.bmp`

- **Purpose**
  - Bitmap strip resource used for small certificate/status icons in list/tree views.

- **Important symbols/config**
  - Loaded via `LoadBitmapW(..., IDB_SMALL_ICONS)` and attached to image lists (`ImageList_Create(16,16,...)`, `ImageList_AddMasked`).
  - Magenta (`RGB(255,0,255)`) is treated as transparency mask in callers.

- **Dependencies**
  - Consumed by UI code in `main.c` for certificate manager, hierarchy tree, and select-certificate dialogs.
  - Depends on resource mapping (`IDB_SMALL_ICONS`) in the module’s `.rc` setup.

- **Integration role**
  - Provides visual status cues (normal/error/warning-like states) that match trust-chain and list presentation logic.

- **Risks / study notes**
  - Binary asset (not self-describing semantically); behavior depends on icon order expected by code.
  - Any pixel/order change can silently break status-icon meaning across multiple dialogs.
  - Keep transparency color and icon dimensions consistent with current `ImageList` assumptions.

