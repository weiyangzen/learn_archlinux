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
