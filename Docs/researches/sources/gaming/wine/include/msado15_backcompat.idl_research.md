# Research: sources/gaming/wine/include/msado15_backcompat.idl

Source group: `group-019940-311892651f44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/msacm.h`
- **Purpose:** Public Win32 Audio Compression Manager (ACM) API contract (drivers, formats/filters, stream conversion).
- **Important symbols/config:** `ACMERR_*`, `ACMDM_*`, `ACM_*ENUMF/*DETAILSF/*SUGGESTF`, `HACM*` handles, `ACMSTREAMHEADER`, `acm*` function family, extensive ANSI/Unicode (`A/W`) typedef macro indirection.
- **Dependencies:** Win32 multimedia types/macros (`MMRESULT`, `FOURCC`, `WAVEFORMATEX`, `WAVEFILTER`, callbacks, `WINELIB_NAME_AW`).
- **Integration role:** Shared ABI between apps, Wine `msacm32` runtime, and codec/filter drivers.
- **Risks:** `#pragma pack(push,1)` ABI sensitivity; `cbStruct` must match exact struct size; `A/W` mismatch; 32/64-bit reserve count differences in `ACMSTREAMHEADER`.
- **Study notes:** Follow lifecycle paths: driver enum/open/details and stream open/prepare/convert/unprepare/close.

### `sources/gaming/wine/include/msacmdlg.h`
- **Purpose:** Resource/control ID definitions for ACM format/filter chooser dialogs.
- **Important symbols/config:** `DLG_ACMFORMATCHOOSE_ID`, `DLG_ACMFILTERCHOOSE_ID`, and control IDs (`*_CMB_*`, `*_BTN_*`).
- **Dependencies:** Consumed by dialog resources and chooser implementations in ACM UI code.
- **Integration role:** Keeps runtime dialog code aligned with `.rc` templates.
- **Risks:** ID collisions or divergence from dialog resources silently break control wiring.
- **Study notes:** Cross-check against format/filter choose structs in `msacm.h` and dialog resource scripts.

### `sources/gaming/wine/include/msacmdrv.h`
- **Purpose:** Driver-side ACM interface/messages and stream instance/header contracts.
- **Important symbols/config:** `ACMDM_*` message IDs, `MAKE_ACM_VERSION`, `ACMDRVOPENDESC*`, `ACMDRVSTREAMINSTANCE`, packed `ACMDRVSTREAMHEADER`, `ACMDRVFORMATSUGGEST`.
- **Dependencies:** `windef.h`, `winbase.h`, `mmsystem.h`, `mmreg.h`, `msacm.h`.
- **Integration role:** Bridge between ACM manager and codec/filter driver implementations.
- **Risks:** Packed header layout must match exactly; private fields (`dwDriver`, prepared buffers) are easy to misuse; one suspicious empty macro `ACMDRVOPENDESC_SECTIONNAME_CHARS`.
- **Study notes:** Map each `ACMDM_STREAM_*` to corresponding `acmStream*` API behavior.

### `sources/gaming/wine/include/msado15_backcompat.idl`
- **Purpose:** Back-compat ADO type library/COM interface definitions (ADODB 2.8 surface).
- **Important symbols/config:** Large enum set (`DataTypeEnum`, `CursorTypeEnum`, etc.), interface hierarchy (`Recordset15->20->21->_Recordset`, `_Connection`, `_Command`, `_Stream`), events (`ConnectionEvents`, `RecordsetEvents`), coclasses in `library ADODB`.
- **Dependencies:** `oaidl.idl`, `stdole2.tlb`, COM automation (`IDispatch`, `VARIANT`, `BSTR`).
- **Integration role:** IDL source for generated headers/proxies/type libraries used by ADO consumers/providers.
- **Risks:** UUID/DISPID/defaultvalue compatibility is strict; enum aliases/typos (e.g. duplicate spellings) must remain for compatibility.
- **Study notes:** Track method IDs and inheritance carefully; automation clients often bind by DISPIDs, not names.

### `sources/gaming/wine/include/msasn1.h`
- **Purpose:** Microsoft ASN.1 runtime API/types for BER/PER encoding/decoding.
- **Important symbols/config:** Core scalar/string ASN.1 typedefs, `ASN1module_t`, encoder/decoder structs, rule enums (`ASN1_PER_RULE_*`, `ASN1_BER_RULE_*`), error codes, option APIs, compare/free helpers.
- **Dependencies:** Win32 base types (`ULONG`, `LONG`, `WCHAR`, `WINAPI`).
- **Integration role:** Common runtime used by generated ASN.1 protocol code in security/network stacks.
- **Risks:** Ownership and allocator pairing (`Create*`/`Close*`/`Free*`), rule/flag mismatch, buffer options misuse, struct packing assumptions.
- **Study notes:** Understand canonical lifecycle: create module -> create encoder/decoder -> encode/decode -> free decoded/encoded -> close module/context.

### `sources/gaming/wine/include/mscat.h`
- **Purpose:** Catalog file administration/parsing APIs for Authenticode catalog workflows.
- **Important symbols/config:** `HCATADMIN/HCATINFO`, `CRYPTCAT_*` flags/errors, `CRYPTCATATTRIBUTE`, `CRYPTCATMEMBER`, `CATALOG_INFO`, `CRYPTCATCDF`, `CryptCATAdmin*` and `CryptCAT*` function families.
- **Dependencies:** `mssip.h`, crypto/signing types (`CERT_STRONG_SIGN_PARA`, `CRYPT_ATTR_BLOB`, `GUID`).
- **Integration role:** Used by trust verification and catalog store management.
- **Risks:** Handle lifecycle complexity; wide-string/buffer sizing; parse callback error handling; hash API version differences (`...FileHandle` vs `...FileHandle2`).
- **Study notes:** Trace common verification flow: acquire admin context -> hash file -> enumerate matching catalogs -> inspect catalog/member attributes.

### `sources/gaming/wine/include/mscoree.idl`
- **Purpose:** CLR hosting COM interfaces and exported host API declarations for `mscoree`.
- **Important symbols/config:** `ICorRuntimeHost`, `ICLRRuntimeHost`, `IHostControl`, `ICLRControl`, `IGCThreadControl`, runtime flags and callback typedefs, CLSID definitions.
- **Dependencies:** `unknwn.idl`; references to GC/validator headers are noted as TODO via `cpp_quote`.
- **Integration role:** Host-facing ABI for loading/managing CLR and AppDomains from native code.
- **Risks:** Mostly `local` interfaces (no general RPC); threading/AppDomain callback correctness is critical; host/CLR control interfaces are version-sensitive.
- **Study notes:** Compare old (`ICorRuntimeHost`) vs newer (`ICLRRuntimeHost`) hosting flows.

### `sources/gaming/wine/include/msctf.idl`
- **Purpose:** Text Services Framework (TSF) COM contract for input, language profiles, ranges, properties, and UI elements.
- **Important symbols/config:** `TF_E_*`/`TF_S_*` HRESULT macros, many GUIDs, key flags/profile flags, core interfaces (`ITfThreadMgr`, `ITfContext`, `ITfRange`, `ITfInputProcessorProfiles`, `ITfKeystrokeMgr`, etc.).
- **Dependencies:** `oaidl.idl`, `comcat.idl`, `textstor.idl`, `ctfutb.idl`.
- **Integration role:** Central ABI for IME/TIP integration, text store interaction, and TSF host/client communication.
- **Risks:** High interface volume and cookie-based sink management; edit-session lock protocol errors can deadlock/fail; many constants mirror TextStore values and must stay aligned.
- **Study notes:** Start from `ITfThreadMgr::Activate` -> document/context creation -> edit sessions/range ops -> sink advisories.

### `sources/gaming/wine/include/msdadc.idl`
- **Purpose:** OLE DB Data Conversion interfaces.
- **Important symbols/config:** `IDataConvert` (`DataConvert`, `CanConvert`, `GetConversionSize`) and `IDCInfo` (`GetInfo`, `SetInfo`) with conversion/info enums.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `oledb.idl`.
- **Integration role:** Shared conversion service between OLE DB providers and consumers.
- **Risks:** `[local]` methods with raw pointers are non-remotable; conversion status/length handling is easy to get wrong.
- **Study notes:** Distinguish capability query (`CanConvert`) from size planning (`GetConversionSize`) and actual conversion (`DataConvert`).

### `sources/gaming/wine/include/msdaguid.h`
- **Purpose:** CLSID definitions for OLE DB support components.
- **Important symbols/config:** `CLSID_EXTENDEDERRORINFO`, `CLSID_OLEDB_ENUMERATOR`, `CLSID_OLEDB_CONVERSIONLIBRARY`, `CLSID_OLEDB_ROWPOSITIONLIBRARY`.
- **Dependencies:** GUID definition macros.
- **Integration role:** Canonical identifiers for COM activation/registration across OLE DB modules.
- **Risks:** Any GUID mismatch breaks activation/interoperability immediately.
- **Study notes:** Link these CLSIDs to implementations and interfaces in OLE DB service components.

### `sources/gaming/wine/include/msdasc.idl`
- **Purpose:** MSDASC (Data Links) automation and initialization interfaces.
- **Important symbols/config:** `IDataSourceLocator`, `IDBPromptInitialize`, `IDataInitialize`; prompt options enum; coclasses `MSDAINITIALIZE`, `DataLinks`; non-WIDL macro shims.
- **Dependencies:** `oaidl.idl`, `ocidl.idl`, `oledb.idl`, `stdole2.tlb`.
- **Integration role:** Supports UI-driven datasource prompting and programmatic datasource creation/init-string handling.
- **Risks:** Init-string/password exposure risk; `LONG_PTR`/`HWND` compatibility via `COMPATIBLE_LONG`; remote `CreateDBInstanceEx` call_as path complexity.
- **Study notes:** Compare `PromptNew/PromptEdit` workflow vs direct `IDataInitialize::GetDataSource/CreateDBInstance`.

### `sources/gaming/wine/include/msdasql.h`
- **Purpose:** Provider-specific GUIDs/property IDs for MSDASQL (OLE DB over ODBC).
- **Important symbols/config:** IIDs (`ISQLRequestDiagFields`, `ISQLGetDiagField`), CLSIDs (`MSDASQL`, enumerator), provider DBPROPSET GUIDs, `KAGPROP_*` property IDs and concurrency values.
- **Dependencies:** GUID macros / OLE DB property conventions.
- **Integration role:** Enables consumers to discover/set MSDASQL-specific capabilities and behaviors.
- **Risks:** Magic numeric property IDs are brittle; typos in symbolic names can propagate confusion without changing ABI.
- **Study notes:** Map each `KAGPROP_*` to expected ODBC attribute/capability behavior during provider initialization.

### `sources/gaming/wine/include/msdelta.h`
- **Purpose:** Type/flag/header definitions for delta-compression patch data (no function declarations here).
- **Important symbols/config:** `DELTA_FILE_TYPE` sets, `DELTA_FLAG_*` transform flags, default flag bundles per architecture, size limits, `DELTA_INPUT/OUTPUT/HASH/HEADER_INFO`.
- **Dependencies:** `windows.h`, `wincrypt.h` (`ALG_ID`, `FILETIME`).
- **Integration role:** Shared wire-format/parameter contract for msdelta-style encode/apply operations implemented elsewhere.
- **Risks:** 64-bit flag/type correctness; overlapping flag values with context-dependent meaning; strict size-limit enforcement; struct field interpretation must match binary format.
- **Study notes:** Focus on executable-normalization flags and architecture-specific default sets.

### `sources/gaming/wine/include/msdshape.h`
- **Purpose:** Data shaping provider identifiers and property enums.
- **Important symbols/config:** `CLSID_DataShapeProvider`, `DBPROPSET_MSDSDBINIT`, `DBPROPSET_MSDSSESSION`, `PROGID_*`, `MSDSDBINITPROPENUM`, `MSDSSESSIONPROPENUM`.
- **Dependencies:** GUID/CLSID types from Windows headers.
- **Integration role:** Used by ADO/OLE DB clients selecting the `MSDataShape` provider and its custom properties.
- **Risks:** Header defines initialized global `const` objects/strings; in some C build modes this can cause multiple-definition linkage issues.
- **Study notes:** Compare with canonical GUID declaration style (`DEFINE_GUID` + `extern`) used in neighboring headers.

### `sources/gaming/wine/include/mshtmcid.h`
- **Purpose:** Command ID constants for MSHTML/HTMLEdit command routing.
- **Important symbols/config:** Large `IDM_*` command space, context/menu ranges, zoom constants (`CMD_ZOOM_*`), host context IDs.
- **Dependencies:** Consumed by command targets/menu handlers; no direct includes.
- **Integration role:** Numeric ABI between UI actions, `IOleCommandTarget`, and host/editor command dispatch.
- **Risks:** Intentional numeric overlaps (e.g., `IDM_JUSTIFYFULL` and `IDM_ZOOMPERCENT` both 50) make naive reverse maps unsafe.
- **Study notes:** Study by ID ranges (editing, insertion, table tools, debug, scrolling) rather than alphabetically.

### `sources/gaming/wine/include/mshtmhst.idl`
- **Purpose:** Host-side MSHTML embedding interfaces and constants.
- **Important symbols/config:** `IDocHostUIHandler(2)`, `ICustomDoc`, `IDocHostShowUI`, `IHostDialogHelper`, `IClassFactoryEx`; `DOCHOSTUIFLAG` enums; exported `ShowHTMLDialog*`/`RunHTMLApplication`.
- **Dependencies:** `ocidl.idl`, `objidl.idl`, `oleidl.idl`, `oaidl.idl`, `docobj.idl`.
- **Integration role:** Lets host applications customize context menus, UI, drag-drop, external automation object, URL translation, and HTML dialogs.
- **Risks:** Security-sensitive override points (`GetExternal`, `TranslateUrl`, `FilterDataObject`); ownership of returned strings/interfaces; mostly local interfaces.
- **Study notes:** Minimal host integration path is `ICustomDoc::SetUIHandler` with selective `IDocHostUIHandler` overrides.

### `sources/gaming/wine/include/msi.h`
- **Purpose:** Main Win32 Windows Installer public API header.
- **Important symbols/config:** Installer state/UI/log/source enums, MSI property name constants (`INSTALLPROPERTY_*`), callback typedefs, huge `Msi*` API surface (product/component/feature/patch/source/transaction/UI).
- **Dependencies:** Optional `wincrypt.h` (unless `_MSI_NO_CRYPTO`), Win32 types/macros, `WINELIB_NAME_AW`.
- **Integration role:** Primary ABI between installers/management tools and MSI engine.
- **Risks:** Buffer-length in/out contracts and handle lifecycle (`MSIHANDLE`) are error-prone; A/W variant misuse; logging flags include aliases with shared bit positions.
- **Study notes:** Learn API families separately: discovery/enumeration, configuration, source list, patch sequencing/apply, UI callbacks, transactions.

### `sources/gaming/wine/include/msidefs.h`
- **Purpose:** MSI database/table attribute constants and summary-property IDs.
- **Important symbols/config:** `msidb*` enums for Upgrade/File/Dialog/Control/CustomAction/etc.; summary info `PID_*` values with explicit undef/redef compatibility block.
- **Dependencies:** None beyond standard preprocessor usage.
- **Integration role:** Used by MSI authoring/inspection code to interpret table bitmasks and package metadata.
- **Risks:** Same bit values reused across different control types by context; include-order sensitivity around `PID_*` redefinitions.
- **Study notes:** Map each enum to the exact MSI table column semantics when decoding packages/actions.

### `sources/gaming/wine/include/msident.idl`
- **Purpose:** COM interfaces for legacy Windows User Identities management.
- **Important symbols/config:** `IUserIdentity`, `IEnumUserIdentity`, `IUserIdentityManager`, error/status HRESULT defines, `CLSID_UserIdentityManager`, flags (`GIF_*`, `UIMI_CREATE_NEW_IDENTITY`, `UIL_FORCE_UI`).
- **Dependencies:** `unknwn.idl`, `ocidl.idl`, `oleidl.idl`, `oaidl.idl`.
- **Integration role:** Supports identity enumeration/logon/logoff and identity-specific storage lookup for host apps.
- **Risks:** Fixed-size caller buffers for names/paths; `[local]` registry-key method is non-remotable; identity-switch cancellation/error handling must be robust.
- **Study notes:** Typical flow: enumerate -> logon/select identity -> query cookie/name/folders -> resolve by cookie as needed.

