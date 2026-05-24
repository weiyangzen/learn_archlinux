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
