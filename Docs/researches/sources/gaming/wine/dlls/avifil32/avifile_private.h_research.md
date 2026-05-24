# Research: sources/gaming/wine/dlls/avifil32/avifile_private.h

Source group: `group-018490-184d02a1748f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/avifil32/Makefile.in`
- **Purpose:** Build recipe for `avifil32.dll` (Wine AVI file support library), including module metadata and source list.
- **Important symbols/config:** `MODULE=avifil32.dll`, `IMPORTS` (`uuid`, `msacm32`, `msvfw32`, `winmm`, `ole32`, etc.), `VER_OLESELFREGISTER=1`, and `dlldata_EXTRADEFS=-DENTRY_PREFIX=avifil32_`.
- **Dependencies:** Pulls in COM/RPC registration support and multimedia stacks (ACM/VfW/MMIO/OLE).
- **Integration role:** Declares all compilation units (`avifile.c`, `api.c`, `acmstream.c`, `editstream.c`, `getframe.c`, `factory.c`, etc.) that together implement API wrappers + COM classes.
- **Risks/study notes:** Build/import mismatches will surface as runtime class factory failures or missing codec/stream behavior.

### FILE: `sources/gaming/wine/dlls/avifil32/acmstream.c`
- **Purpose:** Implements `CLSID_ACMStream` as an `IAVIStream` wrapper that transcodes audio using Audio Compression Manager (ACM).
- **Important symbols/config:** `IAVIStreamImpl` (nested source stream + ACM state), `AVIFILE_OpenCompressor`, conversion macros `CONVERT_STREAM_to_THIS` / `CONVERT_THIS_to_STREAM`, vtable `iacmst`.
- **Dependencies:** `msacm` APIs (`acmStreamOpen/Convert/PrepareHeader`), `IAVIStream` methods from underlying stream, wave formats (`WAVEFORMATEX`).
- **Integration role:** Used by `AVIMakeCompressedStream` in `api.c` for audio encode/decode stream adaptation.
- **Risks:** Refcount strategy AddRef/Release also refs nested stream each call; easy to misuse. Several paths have early returns after allocations (caller lifecycle must clean). `SetInfo` is stub (`E_FAIL`), conversion flags are FIXME.
- **Study notes:** Sample-position mapping is format-dependent and central to correctness; review all paths that call `CONVERT_*` before/after nested stream calls.

### FILE: `sources/gaming/wine/dlls/avifil32/api.c`
- **Purpose:** Exposes high-level AVIFILE/VfW APIs (`AVIFileOpen*`, `AVIStream*`, `AVISave*`, edit/clipboard helpers) mostly as wrappers over COM interfaces.
- **Important symbols/config:** `AVIFILE_CLSIDFromString`, registry-based handler lookup (`AVIFile\\Extensions`, `AVIFile\\Compressors`), global `SaveOpts` state for save-options dialog.
- **Dependencies:** COM (`CoCreateInstance`, `IPersistFile`), registry APIs, ACM/ICM UI (`acmFormatChooseW`, `ICCompressorChoose`), resource IDs/dialog from `avifil32.rc`.
- **Integration role:** Main user-facing API layer routing into `avifile.c`/`acmstream.c`/`editstream.c`/`getframe.c`.
- **Risks:** `AVIFileExit` is stub; multiple clipboard APIs are unsupported stubs; `SaveOpts` global is not thread-safe; complex `AVISaveVW` interleaving/copy loop has many realloc/error branches.
- **Study notes:** `AVISaveVW` is the densest flow (stream creation, optional compression, interleave policy, progress callback, format propagation).

### FILE: `sources/gaming/wine/dlls/avifil32/avifil32.idl`
- **Purpose:** IDL contract defining `IAVIFile`, `IAVIStream`, structs (`AVIFILEINFOW`, `AVISTREAMINFOW`), and coclasses.
- **Important symbols/config:** UUIDs for interfaces/classes (`AVIFile`, `ICMStream`, `WAVFile`, `ACMStream`, `PSFactoryBuffer`), `#pragma makedep proxy/register`.
- **Dependencies:** COM base IDLs (`wtypes.idl`, `unknwn.idl`).
- **Integration role:** Drives proxy/stub and registration glue used by class factory and exported COM activation.
- **Risks/study notes:** ABI stability depends on this layout; method order/signatures must stay aligned with C vtables and `.spec` exports.

### FILE: `sources/gaming/wine/dlls/avifil32/avifil32.rc`
- **Purpose:** Resources: strings, Save Options dialog template, and registry script embedding.
- **Important symbols/config:** String IDs (`IDS_ALLMULTIMEDIA`, `IDS_UNCOMPRESSED`, etc.), `IDD_SAVEOPTIONS` controls (`IDC_STREAM`, `IDC_OPTIONS`, interleave fields), embedded `avifile.rgs`.
- **Dependencies:** `avifile_private.h` resource IDs; consumed by `api.c` dialog/UI code.
- **Integration role:** Supplies user-visible text and registration payload for COM/file handler setup.
- **Risks/study notes:** UI logic in `api.c` assumes these control IDs/text resources; ID drift breaks runtime dialog behavior.

### FILE: `sources/gaming/wine/dlls/avifil32/avifil32.spec`
- **Purpose:** Export table and calling convention map for `avifil32.dll`.
- **Important symbols/config:** `stdcall` and `varargs` entries for AVI APIs, private COM exports (`DllGetClassObject`, `DllRegisterServer`), extern GUID symbols.
- **Dependencies:** Must match implementations in `api.c`, `factory.c`, editstream/getframe modules.
- **Integration role:** Defines binary compatibility surface expected by Windows apps.
- **Risks/study notes:** Any signature mismatch (especially varargs `AVISave*`) is high-impact ABI breakage.

### FILE: `sources/gaming/wine/dlls/avifil32/avifile.c`
- **Purpose:** Core AVI file engine implementing `IAVIFile`, `IAVIStream`, and `IPersistFile` for AVI container read/write/index handling.
- **Important symbols/config:** `IAVIFileImpl`, `IAVIStreamImpl`, stream/index tables, helpers (`AVIFILE_LoadFile`, `AVIFILE_SaveFile`, `AVIFILE_AddFrame`, `AVIFILE_ParseIndex`, `AVIFILE_WriteBlock`).
- **Dependencies:** MMIO (`mmioDescend/CreateChunk/Read/Write/Ascend`), `extrachunk` helpers, VfW structs/types.
- **Integration role:** Backbone backing most APIs in `api.c`; provides actual file parsing, stream access, indexing, and persistence.
- **Risks:** Several known TODO/stubs (`IAVIStreaming` missing, `Delete`/`SetInfo` stub, partial format-change support); non-thread-safe; many manual memory/index resize paths.
- **Study notes:** Understand RIFF traversal + index fallback path (parse `idx1` else reconstruct from `movi`) and save path (headers, movi, idx1, extras).

### FILE: `sources/gaming/wine/dlls/avifil32/avifile.rgs`
- **Purpose:** COM/handler registration script for AVI/WAV classes and extension/compressor mappings.
- **Important symbols/config:** CLSID entries to `avifile.dll`; `AVIFile\\Compressors` maps `auds->ACMStream`, `vids->ICMStream`; extension and RIFF handler maps.
- **Dependencies:** Loaded via resource in `avifil32.rc`; consumed by self-registration.
- **Integration role:** Enables runtime handler discovery in `api.c` (`AVIFileOpen*`, `AVIMakeCompressedStream`, filter building).
- **Risks/study notes:** Incorrect CLSID/progmap breaks handler lookup and default codec/extension routing.

### FILE: `sources/gaming/wine/dlls/avifil32/avifile_private.h`
- **Purpose:** Internal shared definitions, IDs, GUID declarations, and cross-module function prototypes.
- **Important symbols/config:** `MAX_AVISTREAMS=8`, DIB helper macros, dialog/string resource IDs, internal creator APIs (`CreateAVIFile/WAVFile/ACMStream/ICMStream/GetFrame`).
- **Dependencies:** Included by most module sources.
- **Integration role:** Central contract between implementation units.
- **Risks/study notes:** Changing constants (notably `MAX_AVISTREAMS`) has broad behavioral implications; keep header and module assumptions synchronized.

### FILE: `sources/gaming/wine/dlls/avifil32/editstream.c`
- **Purpose:** Implements editable stream composition via `IAVIEditStream` and an `IAVIStream` facade (`CreateEditableStream`, cut/copy/paste/clone/setinfo).
- **Important symbols/config:** `EditStreamTable`, `IAVIEditStreamImpl`, `IID_IEditStreamInternal`, helpers (`AVIFILE_FindStreamInTable`, `AVIFILE_ReadFrame`, `AVIFILE_FormatsEqual`).
- **Dependencies:** Uses stream APIs and `IGetFrame` decompression path for video normalization across edits.
- **Integration role:** Provides non-destructive edit timeline semantics over one/multiple underlying streams.
- **Risks:** Complex segment-table manipulation and refcounting; some methods return wrong object on success (`Copy`/`Clone` assign `&This->IAVIStream_iface`), likely behavioral bug.
- **Study notes:** Decompression mode (`bDecompress`) is key: triggers when keyframe/format continuity cannot be preserved.

### FILE: `sources/gaming/wine/dlls/avifil32/extrachunk.c`
- **Purpose:** Utility for storing/retrieving unknown RIFF chunks outside core AVI structures.
- **Important symbols/config:** `ReadExtraChunk`, `WriteExtraChunk`, `ReadChunkIntoExtra`, `FindChunkAndKeepExtras`.
- **Dependencies:** MMIO APIs and `EXTRACHUNKS` container.
- **Integration role:** Used by `avifile.c` to preserve non-standard metadata during load/save roundtrip.
- **Risks/study notes:** Linear scanning and manual size math; chunk padding/alignment handling is subtle and format-corruption sensitive.

### FILE: `sources/gaming/wine/dlls/avifil32/extrachunk.h`
- **Purpose:** Public internal header for extra-chunk container and helper prototypes.
- **Important symbols/config:** `EXTRACHUNKS { lp, cb }` and four function declarations.
- **Dependencies:** Included where AVI extra metadata needs preservation.
- **Integration role:** Thin interface boundary between core AVI logic and chunk utility implementation.
- **Risks/study notes:** API assumes caller validates lifetime/threading; no ownership abstraction beyond raw pointers.

### FILE: `sources/gaming/wine/dlls/avifil32/factory.c`
- **Purpose:** DLL entry/class factory plumbing (`DllMain`, `DllGetClassObject`) and object activation routing.
- **Important symbols/config:** `IClassFactoryImpl`, global `AVIFILE_hModule`, basename helper `AVIFILE_BasenameW`.
- **Dependencies:** COM class factory interfaces, GUIDs from VfW/private header, proxy fallback via `avifil32_DllGetClassObject`.
- **Integration role:** Connects CLSIDs from registry/IDL to concrete constructors in `avifile.c`, `wavfile.c`, `acmstream.c`, `icmstream.c`.
- **Risks/study notes:** Aggregation checks are class-specific; incorrect routing causes COM activation failures.

### FILE: `sources/gaming/wine/dlls/avifil32/getframe.c`
- **Purpose:** Implements `IGetFrame` for frame retrieval/decompression/resizing from video streams.
- **Important symbols/config:** `IGetFrameImpl`, `IGetFrame_fnSetFormat`, `IGetFrame_fnGetFrame`, compressor lifecycle `AVIFILE_CloseCompressor`.
- **Dependencies:** VfW codec APIs (`ICLocate`, `ICDecompress*`, `ICGetDisplayFormat`), upstream `IAVIStream` format/frame read.
- **Integration role:** Used by public `AVIStreamGetFrameOpen/GetFrame/Close` and edit-stream decompression flows.
- **Risks:** Handles dynamic format changes and buffer growth manually; resize/decompress state transitions are error-prone.
- **Study notes:** Fast-path bypass exists for uncompressed RGB with matching output format; otherwise codec negotiation and palette handling dominate behavior.

