## CHUNK Notes — `sources/gaming/vkd3d-proton/tests/d3d12_dstorage_blobs.h` (chunk `00001/00003`)

### Purpose
- This chunk is a **data-only test fixture header**: it embeds large binary blobs as C byte arrays.
- Based on symbol names, these blobs are for **GDeflate / DirectStorage-related test inputs** used by `d3d12` storage tests.

### Important Symbols / Data
- `const unsigned char gdeflate_test_file_a[]`
- `const unsigned char gdeflate_test_file_b[]` (starts in this chunk, not fully shown)
- No functions, structs, or macros are visible in this chunk; content is raw bytes.

### Configuration / Format Signals
- Byte streams start with repeating header-like prefixes (e.g., `0xfe, 0x01, ...`), suggesting a serialized/compressed container format rather than arbitrary random data.
- Large regions of opaque payload plus occasional structured-looking integer blocks imply mixed metadata + compressed payload layout.

### Dependencies
- Compile-time dependency only: standard C array initialization.
- Runtime dependency is indirect: tests that include this header and parse/decompress these buffers.
- No external file I/O required for these fixtures (integration convenience for CI/tests).

### Integration Role
- Provides deterministic, in-repo binary test vectors for storage/decompression paths.
- Likely used to validate correctness/robustness of DirectStorage GDeflate handling in `vkd3d-proton` test code.

### Risks / Maintenance Concerns
- **Reviewability risk**: binary blob diffs are effectively opaque.
- **Bloat risk**: very large headers increase compile time/object size.
- **Provenance risk**: without generator/source notes, fixture origin and expected decoded output are hard to audit.
- **Corruption risk**: accidental byte edits are hard to detect without strong checksum/expected-output assertions.

### Study Notes (next checks)
- Find all references to these symbols to confirm exact consumers and assertions.
- Look for fixture generation scripts or comments in later chunks/repo docs.
- Verify whether tests also store expected decompressed outputs/hashes to catch silent blob corruption.
