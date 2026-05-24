# Research: sources/gaming/wine/dlls/ole32/tests/propvariant.c

Source group: `group-019295-655e97185264`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ole32/tests/ole2.c`

- **Purpose**: Large conformance suite for `ole32` OLE object lifecycle, data caching, storage stream formats, default handlers, auto-conversion, static object creation, and helper APIs (`OleCreate`, `OleLoad`, `OleRun`, `OleDraw`, `OleDoAutoConvert`, `CreateDataCache`, etc.).
- **Important symbols/configuration**:  
  `DEFINE_EXPECT`/`CHECK_EXPECT*` call-sequence framework, fake COM implementations (`IOleObject`, `IPersistStorage`, `IOleCache`, `IRunnableObject`, `IDataObject`, `IAdviseSink`, `IStorage`), `PresentationDataHeader`, global behavior toggles (`g_showRunnable`, `g_isRunning`, `g_GetMiscStatusFailsWith`, `g_QIFailsWith`), storage model structs (`stream_def`, `storage_def`), and many `todo_wine`/`broken()` compatibility assertions.
- **Dependencies**: COM/OLE (`objbase`, storage APIs, class object registration), GDI/metafile APIs, clipboard formats, registry (`OleSetAutoConvert` paths), temp docfiles/streams.
- **Integration role**: Acts as specification-by-test for Wine’s `ole32` behavior versus native Windows quirks across versions, especially cache serialization and OLE presentation stream handling (`\2OlePresNNN`, `\1CompObj`, `\1Ole`, `CONTENTS`).
- **Risks**: Heavy global mutable state between tests; platform/version-sensitive expectations; registry side effects in auto-convert tests; DPI/device-dependent size expectations; easy regressions in stream layout parsing/writing.
- **Study notes**: Start from `START_TEST(ole2)` call order; track fake interface method tables first; then map each `test_*` function to specific API contracts and expected call sequences.

## FILE: `sources/gaming/wine/dlls/ole32/tests/ole_server.c`

- **Purpose**: End-to-end OLE client/server activation and interface behavior test using a spawned local server process.
- **Important symbols/configuration**:  
  Test CLSIDs (`CLSID_WineTestObject`, `CLSID_UnknownUnmarshal`), `UnknownImpl` and `ClassFactoryImpl`, ref/lock counters (`obj_ref`, `class_ref`, `server_locks`), server entry `ole_server()`, registry helpers (`register_server`, `unregister_server`), process/event orchestration (`start_server`, named events, shared mapping for child failures).
- **Dependencies**: COM activation (`CoRegisterClassObject`, `CoCreateInstance`, `CoGetClassObject`), Windows registry `HKCR\CLSID`, process/thread/event APIs, Wine test harness IPC.
- **Integration role**: Validates how Wine handles local server vs inproc handler activation paths, interface availability (`IUnknown`, `IOleObject`, `IRunnableObject`), and lifecycle/refcount expectations across process boundaries.
- **Risks**: Timing/race sensitivity (init/done events), permission requirements for registry writes, OS-version divergence (noted Vista/XP-era differences), potential orphaned server process on failure.
- **Study notes**: Two execution modes (`-server` child vs main client). Follow registration sequence and compare expectations for `CLSCTX_INPROC_HANDLER` vs `CLSCTX_LOCAL_SERVER`.

## FILE: `sources/gaming/wine/dlls/ole32/tests/propvariant.c`

- **Purpose**: Validates `PROPVARIANT` type support, copy/clear semantics, COM refcount behavior, and serialized property conversion functions.
- **Important symbols/configuration**:  
  `valid_types[]` compatibility matrix (`PROP_V0/V1/V1A/PROP_TODO`), `expect()` result checker, `test_validtypes()`, `test_copy()`, dynamic lookup of `StgConvertPropertyToVariant` / `StgConvertVariantToProperty`, serialized fixtures (`serialized_*`), custom allocator shim and i386 thunk glue for calling convention adaptation.
- **Dependencies**: `ole32` exports (some optional by platform), `PropVariantCopy/Clear`, SAFEARRAY/BSTR APIs, COM memory allocation, architecture-specific calling convention behavior.
- **Integration role**: Encodes cross-version behavioral contract for property variant handling, including invalid vartype handling and serialization round-trip expectations.
- **Risks**: Version-dependent behavior (`broken`, `todo_wine`), architecture-specific thunk path on x86, subtle string-length/encoding cases (embedded NUL BSTR, UTF-8 conversion).
- **Study notes**: Read matrix-driven `test_validtypes()` first; then `test_copy()` refcount checks; finally conversion tests for serialized blob layout expectations.

## FILE: `sources/gaming/wine/dlls/ole32/tests/stg_prop.c`

- **Purpose**: Tests `IPropertyStorage` / `IPropertySetStorage` behavior for create/read/write/delete/commit/revert, code page handling, FMTID-name mapping, and enumeration.
- **Important symbols/configuration**:  
  Core helper `testPropsHelper()` (runs both with property-set wrapper and direct stream), codepage path in `testCodepage()`, mapping checks in `testFmtId()`, raw on-disk property set fixture (`test_prop_data`) used in `test_propertyset_storage_enum()`.
- **Dependencies**: Compound storage APIs (`StgCreateDocfile`, `StgCreatePropSetStg`, `StgCreatePropStg`, `StgOpenPropStg`), property set interfaces, temporary files/streams, PROPVARIANT and CLIPDATA handling.
- **Integration role**: Verifies Wine property-set storage semantics and compatibility with real storage stream naming/format rules (`\5SummaryInformation`, `\5DocumentSummaryInformation`).
- **Risks**: Behavior differs from docs in places (explicitly noted), codepage semantics can be surprising/system-dependent, `todo_wine` spots indicate known divergences, file-based tests depend on filesystem temp behavior.
- **Study notes**: Compare paired execution paths (with/without `IPropertySetStorage`) to isolate wrapper vs raw stream behavior; focus on reserved property IDs (`PID_DICTIONARY`, `PID_CODEPAGE`, `PID_BEHAVIOR`) and enum edge cases (`Skip`, repeated create).

