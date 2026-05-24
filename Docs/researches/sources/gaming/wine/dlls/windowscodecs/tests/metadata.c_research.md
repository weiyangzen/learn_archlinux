# Research: sources/gaming/wine/dlls/windowscodecs/tests/metadata.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/windowscodecs/tests/metadata.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/windowscodecs/tests/metadata.c/chunk-432e73c76b3e-00001-of-00002_research.md` |
| 2 | 262144-285558 | `Docs/researches/chunks/sources/gaming/wine/dlls/windowscodecs/tests/metadata.c/chunk-432e73c76b3e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-432e73c76b3e-00001-of-00002`

## Chunk Notes — `sources/gaming/wine/dlls/windowscodecs/tests/metadata.c` (bytes 0–262144, partial)

### Purpose
This chunk is a large Wine conformance test suite for Windows Imaging Component (WIC) metadata behavior. It validates reader/writer/query APIs across many metadata formats (PNG chunks, GIF blocks, TIFF/IFD/Exif/GPS, JPEG APP0/APP1), including interface exposure, load semantics, enumeration, query syntax, and persist/caching flags.

### Important symbols and configuration
- Core helpers:
  - `check_interface`, `check_persist_classid`, `check_persist_options`, `get_persist_stream`, `load_stream`, `compare_metadata`, `compare_blob`.
  - `test_block_reader_enumerator` for `IEnumUnknown` contract checks.
- Synthetic test payloads:
  - Inline binary metadata blocks (`metadata_tEXt`, `metadata_gAMA`, `metadata_cHRM`, `metadata_hIST`, `metadata_tIME`, `metadata_bKGD_*`, GIF/JPEG samples, APP1/IFD structs).
- Endianness and TIFF/IFD handling:
  - `byte_swap_ifd_data`, `ushort_bswap`, `ulong_bswap`, `ulonglong_bswap`.
- Query path coverage:
  - Extensive `IWICMetadataQueryReader`/`Writer` path parsing tests, schema/name mapping, case/escape rules, wildcard/index behavior.
- Mapping APIs:
  - `WICMapGuidToShortName`, `WICMapShortNameToGuid`, `WICMapSchemaToName`.

### Dependencies
- COM + WIC interfaces/classes from `wincodec.h` / `wincodecsdk.h`.
- OLE/PROPVARIANT conversion and memory APIs (`propvarutil.h`, `CoTaskMemAlloc`, `PropVariantClear`).
- Wine test framework (`wine/test.h`) and `todo_wine` compatibility markers.

### Integration role
- This is test-only code in Wine’s `windowscodecs` test suite.
- It acts as behavioral specification for Wine’s WIC implementation vs. Windows behavior, including edge/error codes and object model expectations.
- Custom mock implementations (`test_writer`, `test_block_writer`, `test_block_enumerator`) are used to isolate query parser and block writer behavior from real codec implementations.

### Risks and fragile areas
- High brittleness: many assertions depend on exact HRESULTs, variant types, and ordering.
- Cross-version/platform variance is explicit (`broken(...)`, `todo_wine`), so failures may reflect expected divergence.
- Manual binary fixtures and packed structs are easy to break if layouts change.
- COM lifetime management is dense; leaks or refcount mismatches are a recurring risk area.

### Study notes
- The chunk ends mid-function in `test_CreateMetadataWriterFromReader` (truncated), so final expectations there are incomplete in this view.
- For onboarding, read in this order:
  1. Helpers (`load_stream`, `compare_metadata`, query/block mock types).
  2. Format-specific tests (`test_metadata_*`).
  3. Query parser tests (`test_queryreader`, `test_metadata_query_writer`).
- Pay special attention to how nested metadata (`APP1 -> IFD -> Exif/GPS`) is surfaced as `VT_UNKNOWN` and then re-queried via `IWICMetadataQueryReader/Writer`.

### Chunk 2: `chunk-432e73c76b3e-00002-of-00002`

## Chunk Research Notes: `sources/gaming/wine/dlls/windowscodecs/tests/metadata.c` (chunk-00002/00002)

### Purpose
This chunk covers the tail of Wine’s WIC metadata test suite, focused on writer-side behavior and query-writer creation/removal semantics. It validates COM API contracts (success/error codes, object formats, enumeration results, and mutation behavior) for `IWICMetadataWriter`, `IWICMetadataQueryWriter`, and factory conversion helpers.

### Important Symbols and Configuration
- Test entry points in this chunk:
  - `test_CreateMetadataWriter`
  - `test_metadata_writer`
  - `test_CreateQueryWriter`
  - `test_CreateQueryWriterFromReader`
  - `test_RemoveMetadataByName`
  - `test_CreateQueryReaderFromBlockReader`
  - `START_TEST(metadata)` runner tail showing invocation order.
- Key GUID/format constants:
  - `GUID_MetadataFormatApp1`, `GUID_MetadataFormatIfd`, `GUID_MetadataFormatChunktEXt`, `GUID_MetadataFormatChunktIME`, `GUID_MetadataFormatUnknown`
  - Container/vendor constants: `GUID_ContainerFormatJpeg`, `GUID_ContainerFormatPng`, `GUID_VendorMicrosoft`
- Option/flag coverage:
  - `WICPersistOptionBigEndian`, `WICPersistOptionNoCacheStream`
  - `WICMetadataCreationFailUnknown`
  - `WICDecodeMetadataCacheOnLoad`
- Error/status expectations exercised heavily:
  - `S_OK`, `S_FALSE`, `E_INVALIDARG`
  - `WINCODEC_ERR_STREAMNOTAVAILABLE`, `WINCODEC_ERR_COMPONENTNOTFOUND`
  - `WINCODEC_ERR_UNSUPPORTEDOPERATION`, `WINCODEC_ERR_UNEXPECTEDMETADATATYPE`
  - `WINCODEC_ERR_PROPERTYNOTFOUND`, `WINCODEC_ERR_INVALIDQUERYREQUEST`
- `todo_wine` marks known behavior gaps vs expected/native behavior.

### Dependencies
- COM and WIC interfaces/classes:
  - `CLSID_WICImagingFactory`, `CLSID_WICApp1MetadataReader`, `CLSID_WICPngDecoder`
  - Interfaces including `IWICComponentFactory`, `IWICImagingFactory`, `IWICMetadataReader/Writer`, `IWICMetadataQueryReader/Writer`, `IWICMetadataBlockReader/Writer`, `IWICBitmapDecoder`, `IWICBitmapFrameDecode`, `IWICStreamProvider`
- Test harness/macros/utilities:
  - `ok`, `todo_wine`, `ARRAY_SIZE`, `wine_dbgstr_guid`, `wine_dbgstr_w`, `debugstr_w`
  - Helper functions/data from earlier file context: `check_persist_options`, `load_stream`, `create_query_reader_from_metadata_reader`, `create_query_writer_from_metadata_reader`, `create_stream`, `create_test_block_writer`, `app1_data`, `pngimage`

### Integration Role
- Acts as behavioral spec coverage for metadata write/query pipelines:
  - Creation path validation (`CreateMetadataWriter`, `CreateQueryWriter`, `CreateQueryWriterFromReader`, `CreateQueryReaderFromBlockReader`)
  - Mutation/readback checks (`SetValue`, `GetValueByIndex`, `RemoveMetadataByName`, enumeration)
  - Boundary/invalid input checks and correct HRESULT mapping.
- The `START_TEST(metadata)` tail confirms this chunk is part of a broad, ordered regression suite across metadata formats and containers.

### Risks and Fragility
- High HRESULT strictness: backend implementation differences can trigger failures on exact code expectations.
- `todo_wine` indicates known incompatibilities; future implementation changes may require expectation flips.
- Relies on specific query path strings/order (e.g., enumerator output like `"/{ushort=256}"`), which is brittle if ordering semantics change.
- COM lifetime management is explicit; missed release/ref changes in implementation can surface as unstable test outcomes.

### Study Notes
- Writer behavior detail: `SetValue` appears to key entries primarily by metadata ID (schema differences may not increase count in tested case).
- Query-writer-from-reader is intentionally constrained: top-level readers often rejected with `WINCODEC_ERR_UNEXPECTEDMETADATATYPE`, while nested query readers can be accepted.
- Unknown format handling is intentionally supported in some creation paths (`CreateQueryWriter`), but can be blocked with fail flags (`WICMetadataCreationFailUnknown`).
- Removal semantics distinguish terminal property removal, handler-level removal, and invalid root-query removal.
