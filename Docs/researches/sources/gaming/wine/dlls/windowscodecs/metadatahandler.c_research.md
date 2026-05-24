# Research: sources/gaming/wine/dlls/windowscodecs/metadatahandler.c

Source group: `group-019712-1d1743830a72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/windowscodecs/metadatahandler.c`

- **Purpose:** Core WIC metadata handler implementation: one COM object exposes `IWICMetadataReader/Writer`, `IWICPersistStream`, and `IWICStreamProvider`, plus an `IWICEnumMetadataItem` enumerator.
- **Important symbols/config:**
  - `MetadataHandler_*` COM methods (`QueryInterface`, refcounting, `GetValue/SetValue/RemoveValue`, `LoadEx`).
  - `MetadataHandlerVtbl` dispatch (`fnLoad`, `fnCreate`, `flags`, `clsid`) drives format-specific behavior.
  - Flags like `METADATAHANDLER_IS_WRITER`, `METADATAHANDLER_FIXED_ITEMS`, persist options (`WICPersistOption*`).
  - Format loaders/constructors: unknown, IFD, EXIF, GPS, APP1 (`Load*Metadata*`, `*_CreateInstance`).
- **Dependencies:** COM/WIC APIs (`IWICMetadata*`, `IWICPersistStream`, `IStream`), `PropVariant*`, helpers from `wincodecs_private.h` (`create_metadata_reader/writer`, `StreamImpl_Create`, etc.).
- **Integration role:** Foundation used by concrete metadata readers/writers (including PNG/GIF/JPEG metadata handlers) and by query logic to resolve nested metadata objects (`VT_UNKNOWN` subreaders).
- **Risks/gaps:**
  - Several stubs: `SetValueByIndex`, `IsDirty`, `Save`, `GetSizeMax`, `SaveEx`, `RefreshStream`.
  - Error cleanup risk in `load_ifd_metadata_internal()`: on mid-loop failure it `free(result)` without clearing already-initialized `PROPVARIANT`s (possible leak).
  - Complex endianness/pointer-tag logic (EXIF/GPS offsets) is correctness-sensitive.
- **Study notes:** Trace `MetadataReader_Create()` → `LoadEx()` → specific `Load*` function; then inspect how `metadataquery.c` consumes nested `VT_UNKNOWN` metadata objects.

---

### `sources/gaming/wine/dlls/windowscodecs/metadataquery.c`

- **Purpose:** Implements metadata query reader/writer behavior and query-string parsing/resolution for WIC (`/path`, schema/id forms, typed literals, GUID short names).
- **Important symbols/config:**
  - `struct query_handler` with object mode (`BLOCK_READER`, `BLOCK_WRITER`, `READER`, `WRITER`).
  - Parser pipeline: `parse_query_*`, `parser_resolve_component_handlers()`, `parse_query()`.
  - Name mapping tables: `guid2name`, `name2schema`, plus `WICMapGuidToShortName`, `WICMapShortNameToGuid`, `WICMapSchemaToName`.
  - Enumerator implementation: `string_enumerator_*` for listing query-addressable items.
- **Dependencies:** WIC metadata interfaces (block and non-block), `PropVariant` conversion utilities, GUID/string conversion helpers.
- **Integration role:** Sits above metadata handlers to provide string-based metadata access used by decoder/encoder/query APIs.
- **Risks/gaps:**
  - `query_handler_SetMetadataByName()` is a stub returning `S_OK` (silent no-op risk for callers expecting mutation).
  - `unsafe_impl_from_IWICMetadataQueryReader()` only accepts this internal vtable; external implementations are rejected.
  - Parser is strict; malformed escapes/types map to WIC-specific errors.
- **Study notes:** Best entry points are `query_handler_GetMetadataByName()` and `RemoveMetadataByName()`; then compare parser component resolution with `MetadataHandler_GetValue()` semantics.

---

### `sources/gaming/wine/dlls/windowscodecs/palette.c`

- **Purpose:** `IWICPalette` implementation, including predefined palettes and bitmap-derived quantization.
- **Important symbols/config:**
  - `PaletteImpl` (`count/colors/type` guarded by `CRITICAL_SECTION`).
  - Predefined generators: gray and halftone families (`generate_*_palette`).
  - Bitmap quantization path: `InitializeFromBitmap()` → `median_cut()`.
  - `WICBitmapPaletteType` drives palette identity checks (`IsBlackWhite`, `IsGrayscale`).
- **Dependencies:** WIC imaging factory/bitmap/lock APIs, format conversion (`WICConvertBitmapSource`), internal `create_instance`.
- **Integration role:** Shared utility used by codecs/converters when palette initialization/copying is requested.
- **Risks/gaps:**
  - `median_cut` is CPU-heavy (repeated histogram scans), so large images may be expensive.
  - Hard cap/contract around `desired` color count (`2..256`) and 24bpp BGR conversion can affect fidelity/perf tradeoffs.
- **Study notes:** Validate behavior with/without transparency and across palette types; `InitializeFromBitmap` intentionally normalizes input to `24bppBGR`.

---

### `sources/gaming/wine/dlls/windowscodecs/pngformat.c`

- **Purpose:** PNG codec entry points plus PNG metadata chunk readers/writers (`tEXt`, `gAMA`, `cHRM`, `hIST`, `tIME`, `bKGD`).
- **Important symbols/config:**
  - Chunk loaders `Load*Metadata()` based on `read_png_chunk()`.
  - Per-chunk item builders (`create_gamma_item`, `create_chrm_items`, etc.) producing `MetadataItem[]`.
  - Reader/writer vtables (`MetadataHandlerVtbl`) and `*_CreateInstance`.
  - Codec object factories: `PngDecoder_CreateInstance`, `PngEncoder_CreateInstance`.
- **Dependencies:** Shared metadata core (`MetadataReader_Create`, `MetadataHandler_FreeItems`), PNG backend helpers (`png_decoder_create`, `png_encoder_create`, `read_png_chunk`), COM/WIC.
- **Integration role:** Bridges PNG container parsing and the generic metadata handler/query framework.
- **Risks/gaps:**
  - Text chunk parsing computes `name_len` from `memchr` result before null-check; malformed chunk without NUL can cause invalid pointer arithmetic.
  - Mostly reader-side logic; writer behavior depends on generic metadata writer + fixed-item constraints.
- **Study notes:** Cross-check chunk registration patterns in `regsvr.c` (`data_offset`, chunk signatures) against these loaders.

---

### `sources/gaming/wine/dlls/windowscodecs/propertybag.c`

- **Purpose:** In-memory `IPropertyBag2` for encoder/options plumbing (named properties + `VARIANT` values).
- **Important symbols/config:**
  - `PropertyBag` arrays: `PROPBAG2 *properties`, `VARIANT *values`, `prop_count`.
  - `CreatePropertyBag2()` deep-copies descriptors, sets `dwHint = i + 1`.
  - `Read`/`Write` resolve by hint or name (`find_item`).
- **Dependencies:** COM `IPropertyBag2`, `VariantCopy/Clear`, memory APIs.
- **Integration role:** Simple configuration substrate for WIC components that expose tunable options.
- **Risks/gaps:**
  - `Write` is not atomic across multi-property updates (explicit FIXME).
  - Unknown names return `E_FAIL`; no dynamic property addition.
  - `LoadObject` is stubbed (`E_NOTIMPL`).
- **Study notes:** Good file to understand option type enforcement (`WINCODEC_ERR_PROPERTYUNEXPECTEDTYPE`) and hint-based fast path.

---

### `sources/gaming/wine/dlls/windowscodecs/proxy.c`

- **Purpose:** Large set of proxy/thunk exports forwarding calls to real WIC interfaces; compatibility glue for expected entry points.
- **Important symbols/config:**
  - One-line `_Proxy_W` wrappers for many interfaces (`IWICImagingFactory`, decoders/encoders, palette, metadata query, etc.).
  - `WICSetEncoderFormat_Proxy()` contains real logic: negotiate frame pixel format and convert source if needed.
  - Minor guard: `IWICBitmapFrameEncode_WriteSource_Proxy_W()` nulls invalid rect sizes.
- **Dependencies:** Entire WIC COM surface, plus internal `ImagingFactory_CreateInstance` and `WICConvertBitmapSource`.
- **Integration role:** ABI-facing adapter layer; ensures callers can use exported proxy names while implementation stays in core interfaces.
- **Risks/gaps:**
  - Mostly pass-through, so behavior mirrors underlying components; limited local validation.
  - `WICSetEncoderFormat_Proxy()` ignores non-null palette (`FIXME`), which may diverge from expected palette-aware flows.
- **Study notes:** Treat this as dispatch glue; functional debugging usually belongs in target interface implementations, not here.

---

### `sources/gaming/wine/dlls/windowscodecs/regsvr.c`

- **Purpose:** Self-registration/unregistration for WIC categories, codecs, metadata handlers, converters, and pixel formats via registry writes.
- **Important symbols/config:**
  - Registration helpers per class: `register_*` / `unregister_*`.
  - Declarative tables: `decoder_list`, `encoder_list`, `converter_list`, `metadatareader_list`, `metadatawriters_list`, `pixelformat_list`, plus pattern/mask definitions.
  - Category wiring: `CATID_WICBitmapDecoders`, `CATID_WICMetadataReader`, etc.; `DllRegisterServer` orchestrates full sequence.
- **Dependencies:** Win32 registry APIs (`RegCreateKeyExW`, `RegSetValueEx*`, `RegDeleteTreeW`), GUID/string conversion, WIC GUID constants.
- **Integration role:** Publishes component discovery metadata so WIC factory/category lookup can instantiate the right implementations and metadata readers.
- **Risks/gaps:**
  - Large manual tables are drift-prone; codec capability changes must be reflected here and in actual implementation.
  - Partial-registration failure can leave intermediate keys (best-effort cleanup, but no transactional registry semantics).
- **Study notes:** Use this file as the authoritative map from CLSIDs/formats/chunk signatures to components; cross-reference with concrete implementation files when tracing discovery issues.

