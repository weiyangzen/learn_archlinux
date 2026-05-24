# Research: sources/gaming/wine/dlls/gdi32/enhmetafile.c

Source group: `group-018843-0bd62b250bb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/gdi32/enhmetafile.c`

- **Purpose**: Core Enhanced Metafile (EMF) load/copy/delete/enumerate/playback implementation for `gdi32`, including EMF↔WMF conversion support (`SetWinMetaFileBits`, `GetWinMetaFileBits` path pieces).
- **Important symbols/config**:
  - Handle/object lifecycle: `ENHMETAFILEOBJ`, `EMF_Create_HENHMETAFILE`, `EMF_Delete_HENHMETAFILE`, `EMF_GetEnhMetaHeader`.
  - Playback engine: `PlayEnhMetaFileRecord` (large `EMR_*` dispatch), `EnumEnhMetaFile`, `PlayEnhMetaFile`.
  - Transform/mapping state: `enum_emh_data`, `EMF_Update_MF_Xform`, `EMF_SetMapMode`, `EMF_FixIsotropic`, save/restore stack helpers.
  - EMF metadata APIs: `GetEnhMetaFile*`, `GetEnhMetaFileBits`, `GetEnhMetaFileHeader`, description/palette entry functions.
- **Dependencies**:
  - Heavy Win32 GDI API usage plus Wine internals (`NtGdiCreateClientObj`, `set_gdi_client_ptr`, `is_meta_dc`, `NtGdi*` helpers).
  - `gdi_private.h` for private structs/constants (`DIB_PAL_INDICES`, `emf_in_wmf_comment`, miter-limit struct mismatch fix).
  - Critical section `enhmetafile_cs` for client-object pointer safety.
- **Integration role**:
  - Runtime EMF playback bridge used by external APIs declared in `gdi32.spec`.
  - Connects with classic metafile path via `SetWinMetaFileBits` and embedded comment extraction (`WMFC_MAGIC` chunks).
  - Central compatibility surface for application rendering correctness.
- **Risks / gaps**:
  - Large switch has many `FIXME`/unimplemented `EMR_*`; behavior divergence likely for uncommon records.
  - Several record handlers trust offsets/lengths more than strict hardened parsing; malformed EMF risk area.
  - Frequent heap allocations per record (`*_16` point conversions, text/poly arrays) can be performance hot spots.
  - Win9x-vs-NT transform emulation is subtle and regression-prone.
- **Study notes**:
  - Prioritize tests around transform sequencing (`SETMAPMODE`, viewport/window changes, `MODIFYWORLDTRANSFORM`).
  - Fuzz/validate offset-based records (`offBmi*`, `offBits*`, text offsets).
  - Compare with `metafile.c` playback for parity assumptions and object-table lifecycle.

---

## FILE: `sources/gaming/wine/dlls/gdi32/gdi32.rc`

- **Purpose**: Resource script defining localized string-table entries for charset/language names used by GDI-facing UI/messages.
- **Important symbols/config**:
  - `STRINGTABLE` IDs: `IDS_WESTERN`, `IDS_CYRILLIC`, `IDS_CHINESE_BIG5`, `IDS_SYMBOL`, etc.
  - `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`.
  - `#pragma makedep po` indicates translation build dependency flow.
- **Dependencies**:
  - `resource.h` for `IDS_*` numeric constants.
  - Wine resource/PO tooling for localization extraction.
- **Integration role**:
  - Supplies user-visible labels consumed elsewhere in gdi32/font/charset presentation paths.
- **Risks / gaps**:
  - Hardcoded English defaults only; localization quality depends on external PO coverage.
  - String consistency issues can propagate to UI/tests expecting exact names.
- **Study notes**:
  - Cross-check `resource.h` ID mapping and any callers that parse/compare these literals.

---

## FILE: `sources/gaming/wine/dlls/gdi32/gdi32.spec`

- **Purpose**: Export table/ABI contract for `gdi32.dll` in Wine; maps ordinals/names to implementations, forwards, or stubs.
- **Important symbols/config**:
  - Declares EMF/WMF APIs (`GetEnhMetaFile*`, `PlayEnhMetaFile*`, `SetWinMetaFileBits`, etc.) and many GDI primitives.
  - Mixed entries: `stdcall` implementations, forwarded `NtGdi*` calls to `win32u`, and numerous `stub` placeholders.
  - Ordinal-only stub block at top (`1000+`) and special extern exports (`pfnRealizePalette`, `pfnSelectPalette`).
- **Dependencies**:
  - Must match function signatures in C sources and loader expectations.
  - Tight coupling with `win32u` syscall surface for forwarded entries.
- **Integration role**:
  - Defines what apps can import and how calls route into Wine’s user/kernel split.
  - Reveals implementation completeness surface for GDI APIs.
- **Risks / gaps**:
  - Signature or calling-convention mismatch here causes hard ABI breakage.
  - Stubbed exports can silently degrade app behavior depending on fallback expectations.
- **Study notes**:
  - For any behavior bug, verify spec entry first (implemented vs stub vs forward).
  - Track spec changes alongside corresponding C implementation/test updates.

---

## FILE: `sources/gaming/wine/dlls/gdi32/gdi_private.h`

- **Purpose**: Internal gdi32 private header for client-object plumbing, metafile/EMF constants, and internal API prototypes.
- **Important symbols/config**:
  - Client pointer and handle helpers: `set_gdi_client_ptr`, `get_gdi_client_ptr`, `gdi_handle_type`, `is_meta_dc`.
  - Metafile constants/types: `METAFILE_MEMORY`, `METAFILE_DISK`, `MFVERSION`, `WMFC_MAGIC`, `emf_in_wmf_comment`.
  - Compatibility struct fix: private `struct emr_set_miter_limit` (serialized DWORD vs public float mismatch).
  - Large prototype sets for `METADC_*`, `EMFDC_*`, spool helpers.
  - Utility inlines: `get_dib_stride`, `get_dib_info_size`.
- **Dependencies**:
  - Includes `ntgdi.h` and Win32 headers; shared across many gdi32 translation units.
- **Integration role**:
  - Contract layer between gdi32 modules (`metadc.c`, `metafile.c`, `enhmetafile.c`, EMF recorder paths).
  - Encodes subtle format knowledge reused by record parsing/serialization.
- **Risks / gaps**:
  - Internal/public structure mismatch areas are easy to misuse if callers include wrong type.
  - Shared helpers impact many callsites; small changes have broad regression blast radius.
- **Study notes**:
  - Treat this as schema reference for WMF/EMF comment embedding and DIB metadata sizing logic.

---

## FILE: `sources/gaming/wine/dlls/gdi32/icm.c`

- **Purpose**: Partial Image Color Management API implementation for profile enumeration/retrieval and stubbed profile-setting/registry update calls.
- **Important symbols/config**:
  - Hardcoded defaults: `color_path`, `default_profile`.
  - Profile APIs: `EnumICMProfilesA/W`, `GetICMProfileA/W`.
  - Stubs with basic parameter validation: `SetICMProfileA/W`, `UpdateICMRegKeyA/W`, `GetLogColorSpaceA/W`.
- **Dependencies**:
  - Registry access (`RegOpenKeyW`, `RegEnumValueW`) at `HKLM\Software\Microsoft\Windows NT\CurrentVersion\ICM\mntr`.
  - `get_dc_attr` used to validate HDC existence.
  - ANSI/Unicode conversion via `WideCharToMultiByte`.
- **Integration role**:
  - Provides minimal compatibility for apps querying ICC profile file paths.
  - Bridges DC validity checks with profile-path discovery.
- **Risks / gaps**:
  - Functional incompleteness: multi-profile support missing, many functions are stubbed-success.
  - Hardcoded fallback path can diverge from real Windows configuration behavior.
  - Return semantics (e.g., `EnumICMProfilesW` returning `-1` in several paths) may surprise callers.
- **Study notes**:
  - Good candidate for conformance tests around buffer sizing/error codes and multi-profile enumeration behavior.

---

## FILE: `sources/gaming/wine/dlls/gdi32/metadc.c`

- **Purpose**: Implements recording-side classic WMF metafile DC (`CreateMetaFile*`, `CloseMetaFile`) and serialization of GDI operations into `METARECORD`s.
- **Important symbols/config**:
  - State object: `struct metadc` (header buffer, object handle table, disk file handle, selected pen/brush/font).
  - Record writers: `metadc_param*` helpers and `metadc_write_record`.
  - Object serialization paths: `metadc_create_brush/font/pen/palette/region`.
  - Exported `METADC_*` functions map live GDI calls to WMF records.
- **Dependencies**:
  - Internal handle tracking via `GDI_hdc_using_object`/`GDI_hdc_not_using_object`.
  - DIB metadata sizing from `get_dib_info_size`.
  - Uses `NtGdiCreateClientObj` for METADC object lifecycle.
- **Integration role**:
  - Producer side for WMF consumed later by `metafile.c` playback/enumeration.
  - Also indirectly used by EMF-to-WMF conversion flow (`GetWinMetaFileBits` creates a meta DC and replays EMF into it).
- **Risks / gaps**:
  - 16-bit WMF format constraints (casts to `SHORT`/`INT16`) can truncate/extreme-coordinate data.
  - Dynamic handle-table growth lacks explicit failure checks after `HeapReAlloc` in some paths.
  - Large per-op allocations for bitmap/text/region serialization can stress performance.
- **Study notes**:
  - Review object lifetime correctness around select/delete and `METADC_DeleteObject` callback paths.
  - Validate extended-pen/brush conversion fidelity vs native WMF writers.

---

## FILE: `sources/gaming/wine/dlls/gdi32/metafile.c`

- **Purpose**: Classic WMF object management, loading/copying/raw bits APIs, record playback (`PlayMetaFileRecord`), enumeration, and EMF→WMF conversion helpers.
- **Important symbols/config**:
  - HMETAFILE lifecycle: `MF_Create_HMETAFILE`, `DeleteMetaFile`, `GetMetaFileA/W`, `SetMetaFileBitsEx`, `GetMetaFileBitsEx`.
  - Playback stack: `PlayMetaFile`, `EnumMetaFile`, `PlayMetaFileRecord`.
  - Conversion helpers: `add_mf_comment`, `set_window`, `GetWinMetaFileBits`, plus region/text helper parsers.
  - Thread safety via `metafile_cs` around handle-to-memory object access.
- **Dependencies**:
  - Uses `gdi_private.h` constants and comment structure (`WMFC_MAGIC`, `emf_in_wmf_comment`).
  - Interacts with EMF API (`GetEnhMetaFileBits`, `PlayEnhMetaFile`) for conversion.
  - Extensive Win32 GDI calls for replay.
- **Integration role**:
  - Consumer/dispatcher for WMF streams emitted by `metadc.c`.
  - Legacy compatibility layer for apps still using 16-bit metafile semantics and APIs.
- **Risks / gaps**:
  - `PlayMetaFileRecord` has unimplemented record types and mixed robustness on malformed records.
  - Some code assumes structurally valid WMF data; malformed stream handling is partial.
  - EMF comment checksum/embedding logic is delicate and format-sensitive.
- **Study notes**:
  - Audit `PlayMetaFileRecord` branches with size/offset arithmetic (`bitmap_info_size`, text record parsing).
  - Compare region reconstruction (`MF_Play_MetaCreateRegion`) with recorder format in `metadc_create_region` for round-trip integrity.

