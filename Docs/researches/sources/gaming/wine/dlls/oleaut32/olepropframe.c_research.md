# Research: sources/gaming/wine/dlls/oleaut32/olepropframe.c

Source group: `group-019300-c6a124ecfcce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/oleaut32/olepicture.c`
- **Purpose:** Implements Wine’s `CLSID_StdPicture` object (`IPicture`, `IDispatch`, `IPersistStream`, `IConnectionPointContainer`) including load/render/save paths for bitmap/icon/metafile image types.
- **Important symbols/config:** `OLEPictureImpl`, `BITMAP_FORMAT_*`, `wicformats[]`, `loadtime_magic` (`0xdeadbeef` sentinel), `keepOrigFormat`, HIMETRIC conversion helpers (`xpixels_to_himetric`, `ypixels_to_himetric`), `render_masked_bitmap`.
- **Dependencies:** GDI (`HBITMAP`, `HICON`, metafile APIs), COM automation (`IPersistStream`, connection points), WIC (`IWIC*`, `GUID_ContainerFormat*`), URLMON (`CoInternetParseUrl`, URL moniker bind).
- **Integration role:** Backend for `OleCreatePictureIndirect`, `OleLoadPicture`, `OleLoadPictureEx`, `OleLoadPictureFile`, `OleLoadPicturePath`, and class factory hook `_get_STDPIC_CF`.
- **Risks/gaps:** Many partial stubs (`IsDirty`, `EnumConnectionPoints`, `OleSavePictureFile`, some format save paths), 64-bit `IDispatch::Invoke(DISPID_PICT_RENDER)` passes `NULL` bounds rect, allocator-mixing risk (`calloc/free` vs `HeapAlloc/HeapFree` on `This->data` in some paths), and format preservation only partially honored.
- **Study notes:** Loader heuristics for optional `lt\0\0 + length` stream header are subtle; alpha handling creates XOR/mask bitmaps from BGRA; HIMETRIC behavior is DPI-derived and central to `Render` source/destination mapping.

## `sources/gaming/wine/dlls/oleaut32/olepropframe.c`
- **Purpose:** Implements property frame creation (`OleCreatePropertyFrameIndirect`/`OleCreatePropertyFrame`) and a minimal `IPropertyPageSite`.
- **Important symbols/config:** `PropertyPageSite`, `property_sheet_proc`, `PropertyPageSiteVtbl`, `OCPFIPARAMS` validation, `PSP_DLGINDIRECT|PSP_USETITLE`.
- **Dependencies:** `IPropertyPage` COM interfaces, Win32 property sheet APIs (`CreatePropertySheetPageW`, `PropertySheetW`), `comctl32` dialog resource `IDD_PROPSHEET` (1006) for font-based sizing.
- **Integration role:** Host-side bridge that instantiates CLSID-listed property pages, sets objects/page site, activates/deactivates pages inside a generated property sheet.
- **Risks/gaps:** `GetPageContainer` and `TranslateAccelerator` are `E_NOTIMPL`; several failures are `continue` paths (partial page sets possible); sizing relies on resource/font probing and may differ by environment.
- **Study notes:** Dialog template is synthesized per page from `PROPPAGEINFO.size` scaled by measured dialog font metrics, not from page-provided dialog templates.

## `sources/gaming/wine/dlls/oleaut32/recinfo.c`
- **Purpose:** Implements `IRecordInfo` for typelib-defined `TKIND_RECORD` types, including record lifecycle, field access, and metadata lookup.
- **Important symbols/config:** `IRecordInfoImpl`, `fieldstr`, `copy_to_variant`, `copy_from_variant`, `GetRecordInfoFromGuids`, `GetRecordInfoFromTypeInfo`.
- **Dependencies:** `ITypeLib`/`ITypeInfo` metadata APIs (`GetTypeAttr`, `GetVarDesc`, docs), `VariantChangeType`, `SafeArrayCopy/Destroy`, BSTR/COM memory rules.
- **Integration role:** Supplies record semantics used by Automation (notably VT_RECORD handling in safearrays and marshaling paths).
- **Risks/gaps:** `PutFieldNoCopy` unimplemented; type handling is selective (`FIXME` for unsupported `VARTYPE`s); behavior depends on correct `VAR_PERINSTANCE` metadata; partial field population if typelib queries fail.
- **Study notes:** Alias typeinfos (`TKIND_ALIAS`) are resolved before record construction; `RecordCopy` deep-copies BSTR/interface/safearray and raw-copies primitive-sized fields via `get_type_size()`.

## `sources/gaming/wine/dlls/oleaut32/resource.h`
- **Purpose:** Defines resource IDs for localized automation strings.
- **Important symbols/config:** `IDS_TRUE..IDS_OFF` booleans and `IDS_MTH_1..IDS_MTH_12` alternative month names.
- **Dependencies:** Included by resource/string-loading code in `oleaut32`.
- **Integration role:** Shared constants for localization lookup consistency.
- **Risks/gaps:** None in-file; correctness depends on `.rc` string table alignment with these IDs.
- **Study notes:** Comment notes XP-style localization nuance for alternative month names.

## `sources/gaming/wine/dlls/oleaut32/safearray.c`
- **Purpose:** Core `SAFEARRAY` implementation: descriptor/data allocation, creation/copy/redim/destroy, element get/put, bounds/indexing, and metadata (IID/record info/vartype).
- **Important symbols/config:** hidden pre-header storage (`SAFEARRAY_HIDDEN_SIZE`, hidden DWORD/IID/IRecordInfo slots), `SAFEARRAY_GetCellCount`, `SAFEARRAY_SetFeatures`, `ignored_copy_features`, `FADF_*` feature logic.
- **Dependencies:** COM task allocator, `Variant*`, `IRecordInfo`, `SafeArray*` API contracts.
- **Integration role:** Fundamental Automation container used by variants, records, and RPC user marshalers.
- **Risks/gaps:** Cell-count multiplication can overflow silently; lock counter comments/constants are inconsistent; notes admit native lock semantics aren’t thread-safe; VT_RECORD only supported through `*Ex` creators with extra metadata.
- **Study notes:** Dimension bounds are stored in reversed order relative to API-facing indexing; copy paths are type-specialized (BSTR/VARIANT/interface/record deep handling vs raw memcpy).

## `sources/gaming/wine/dlls/oleaut32/thunks.c`
- **Purpose:** Provides architecture-specific assembly thunks (`call_method`, `call_float_method`, `call_double_method`) to invoke methods with dynamically prepared argument blocks.
- **Important symbols/config:** per-arch `__ASM_GLOBAL_FUNC` bodies for `__i386__`, `__x86_64__`, `__aarch64__`, `__arm__`; stack/register marshalling and alignment sequences.
- **Dependencies:** `wine/asm.h`, ABI/calling-convention details for each target architecture.
- **Integration role:** Low-level helper for automation/typelib invocation machinery where call targets and argument layouts are computed at runtime.
- **Risks/gaps:** High ABI fragility (register/stack layout correctness is critical); no generic C fallback; behavior limited to compiled arch blocks.
- **Study notes:** x64 path reserves at least 4 argument slots (shadow space behavior) and mirrors first args into both GPR and XMM registers to satisfy mixed-signature calls.

## `sources/gaming/wine/dlls/oleaut32/typelib.h`
- **Purpose:** Internal binary layout definitions for typelib parsing/serialization, covering both `MSFT` and `SLTG` formats.
- **Important symbols/config:** signatures (`MSFT_SIGNATURE`, `SLTG` magic), macros (`MSFT_HREFTYPE_*`), large struct families (`MSFT_Header`, `MSFT_SegDir`, `MSFT_TypeInfoBase`, `SLTG_*`), and proxy/stub CLSIDs (`CLSID_PSDispatch`, etc.).
- **Dependencies:** Win32/OLE type definitions; consumers in typelib reader/writer and marshaling code.
- **Integration role:** Shared schema contract for decoding non-public typelib file internals across oleaut32 components.
- **Risks/gaps:** Many reserved/unknown fields and undocumented semantics; strict packing/endianness sensitivity; parser correctness depends on defensive bounds checks outside this header.
- **Study notes:** File format split is explicit: `ICreateTypeLib` (`SLTG`) vs `ICreateTypeLib2` (`MSFT`), with different segment/index/reference models.

## `sources/gaming/wine/dlls/oleaut32/usrmarshal.c`
- **Purpose:** Implements Automation RPC user marshal/unmarshal routines (`BSTR`, `VARIANT`, `LPSAFEARRAY`, cleanup helpers) and numerous COM proxy/stub wrappers.
- **Important symbols/config:** `BSTR_User*`, `VARIANT_User*`, `LPSAFEARRAY_User*`, `CLEANLOCALSTORAGE_User*`, `get_type_size`, `SAFEARRAY_GetUnionType`, `interface_user_*` helpers, many interface `*_Proxy`/`*_Stub` functions.
- **Dependencies:** NDR/RPC conventions, ole32 exported `WdtpInterfacePointer_User*`, `oleauto`/`typelib`/`ocidl` COM interfaces, variant/safearray runtime.
- **Integration role:** Cross-process ABI glue for Automation data and typelibs; ensures temporary remote descriptors are released using `CLEANLOCALSTORAGE`.
- **Risks/gaps:** Multiple `FIXME`/`E_NOTIMPL` paths (record marshalling, HFONT marshalling, some typeinfo/typecomp APIs, property bag safearray cases); unmarshalling has explicit “should have limits” comments for bounds/element sizes; robustness depends on strict wire validation.
- **Study notes:** `VARIANT` wire encoding uses a custom header plus type-specific payload; byref variants allocate pointee storage during unmarshal; safearray bounds are marshaled in reverse order to match storage layout conventions.

