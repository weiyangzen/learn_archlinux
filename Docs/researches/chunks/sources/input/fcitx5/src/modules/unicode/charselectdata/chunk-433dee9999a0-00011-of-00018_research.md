## CHUNK `chunk-433dee9999a0-00011-of-00018` (`charselectdata` bytes `2621440-2883584`)

### Purpose
This chunk is part of the **`unihan_strings` payload** in the binary data file consumed by `CharSelectData`.  
It stores large volumes of **NUL-separated textual metadata** for Han characters (definitions/readings/romanizations), used by Unicode character lookup and search.

### Important symbols / configuration
- File format is defined by `gen.py` and read by `charselectdata.cpp`.
- Header offsets (little-endian `uint32`) place this chunk in:
  - `unihan_strings begin` at header byte `32` (value `2350917`)
  - `unihan_offsets begin` at header byte `36` (value `3654502`)
- `CharSelectData::unihanInfo()` performs binary search in the Unihan offset table, then resolves string offsets into this string pool.
- `CharSelectData::createIndex()` also indexes these Unihan strings for text search (`find()`).

### Dependencies
- Producer: [`gen.py`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/unicode/gen.py)
- Consumer/parser/indexer: [`charselectdata.cpp`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/unicode/charselectdata.cpp)
- Loader API: [`charselectdata.h`](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/src/modules/unicode/charselectdata.h)

### Integration role
- This chunk is not executable logic; it is **data backing**:
  - Unihan info panel content
  - Full-text matching for Unicode search
- Runtime flow: `load()` reads blob -> `createIndex()` tokenizes string content -> `find()` and `unihanInfo()` query through offsets into this region.

### Risks
- **Format coupling risk**: Parser assumes strict binary layout and fixed record sizes; generator/parser drift will corrupt lookups.
- **Data quality risk**: Content includes mixed scripts/romanizations/transliteration conventions; malformed upstream text can degrade search relevance.
- **Memory/index cost**: This region is large and heavily tokenized; startup indexing and memory footprint are sensitive to string volume.
- **Endian/width sensitivity**: code explicitly handles little-endian conversions; mistakes here would silently break lookup correctness.

### Study notes
- The visible pattern (`definition\0reading\0...`) matches Unihan-style fields, confirming this is dictionary-like metadata, not nameslist/control data.
- For debugging, verify header offsets first, then inspect unihan offset entries and target strings; this chunk should decode as contiguous UTF-8-ish text segments separated by `0x00`.
