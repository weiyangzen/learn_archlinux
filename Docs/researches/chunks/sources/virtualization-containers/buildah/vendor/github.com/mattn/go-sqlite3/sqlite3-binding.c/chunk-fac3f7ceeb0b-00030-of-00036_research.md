## Chunk `chunk-fac3f7ceeb0b-00030-of-00036` Research Notes

### 1) FTS Unicode tail (`fts3_unicode2.c` end)
- **Purpose:** Final part of FTS3/FTS4 Unicode normalization utilities used for token folding/search matching.
- **Important symbols:**
  - `remove_diacritic(int c, int bComplex)`: maps accented lowercase codepoints to base ASCII letter when possible.
  - `sqlite3FtsUnicodeIsdiacritic(int c)`: checks combining diacritic range.
  - `sqlite3FtsUnicodeFold(int c, int eRemoveDiacritic)`: uppercase-to-lowercase folding + optional diacritic stripping.
- **Implementation pattern:** large static lookup tables + binary search for fast codepoint mapping.
- **Config gates:** compiled only with `SQLITE_ENABLE_FTS3` or `SQLITE_ENABLE_FTS4`, and not `SQLITE_DISABLE_FTS3_UNICODE`.
- **Risk notes:** behavior for uppercase diacritic stripping is explicitly “undefined”; correctness relies on table integrity and assumptions via `assert()`.

### 2) `json.c` core: JSON/JSON5/JSONB engine
- **Purpose:** Core JSON subsystem in SQLite, including text JSON parsing, JSON5 extensions, binary JSONB encoding/decoding, mutation, validation, and SQL function frontends.
- **Key types/symbols:**
  - JSONB type tags: `JSONB_NULL..JSONB_OBJECT`.
  - `JsonParse`, `JsonString`, `JsonCache`.
  - Parsing/encoding: `jsonTranslateTextToBlob()`, `jsonConvertTextToBlob()`, `jsonTranslateBlobToText()`, `jsonTranslateBlobToPrettyText()`.
  - Validation: `jsonbPayloadSize()`, `jsonbValidityCheck()`, `jsonValidFunc()`, `jsonErrorFunc()`.
  - Path/edit: `jsonLookupStep()`, `jsonBlobEdit()`, `jsonInsertIntoBlob()`, `jsonRemoveFunc()`, `jsonSetFunc()`.
  - Merge patch: `jsonMergePatch()` (RFC 7396 behavior).
- **Configuration/flags:**
  - `#ifndef SQLITE_OMIT_JSON`
  - `JSON_MAX_DEPTH` from `SQLITE_JSON_MAX_DEPTH` (default 1000)
  - `SQLITE_BUG_COMPATIBLE_20250510` affects `\0` escape behavior in JSON5 parsing.
  - `JSON_BLOB`, `JSON_JSON`, `JSON_SQL`, `JSON_ISSET`, `JSON_ABPATH` control function behavior.
- **Dependencies:** deep usage of SQLite internals (`sqlite3_value_*`, `sqlite3_result_*`, `sqlite3_get/set_auxdata`, `sqlite3DbMalloc*`, RCStr APIs, virtual table APIs).
- **Integration role:** this chunk contains the core runtime implementation and function registration path via `sqlite3RegisterJsonFunctions()`.

### 3) JSON SQL surface + virtual tables
- **Scalar/aggregate functions registered:** `json`, `jsonb`, `json_extract`, `json_set`, `json_insert`, `json_replace`, `json_patch`, `json_valid`, `json_type`, `json_pretty`, `json_quote`, plus `json_group_array/object` and JSONB variants.
- **Virtual table support (`json_each` / `json_tree` / JSONB variants):**
  - Cursor/state types: `JsonEachCursor`, `JsonParent`, `JsonEachConnection`.
  - Module entrypoints: `jsonEachConnect/Open/Filter/Next/Column/BestIndex` and `jsonEachModule`.
  - Path walking and projection are done over JSONB parse blobs.
- **Risk notes:**
  - Mixed text/BLOB semantics are intentionally backward-compatible (BLOB can fall back to text interpretation in some paths).
  - Superficial JSONB validation (`jsonArgIsJsonb`) can accept blobs later found malformed in deeper traversal.
  - Many error paths depend on careful `oom`/`eErr` state transitions.

### 4) `rtree.c` beginning (partial)
- **Purpose in this chunk:** starts R-Tree/R*-Tree virtual table implementation and low-level node encoding/decoding.
- **Important symbols shown:**
  - Core structs: `Rtree`, `RtreeNode`, `RtreeCursor`, `RtreeCell`, `RtreeConstraint`, `RtreeSearchPoint`.
  - Node I/O and lifecycle: `nodeAcquire()`, `nodeWrite()`, `nodeRelease()`, hash table helpers.
  - Serialization helpers: `readInt16/readCoord/readInt64`, `writeInt16/writeCoord/writeInt64`.
  - Query queue primitives: `rtreeSearchPoint*`, priority queue logic, constraint checks.
- **Configuration gates/macros:**
  - Enabled under `SQLITE_ENABLE_RTREE` and virtual table support.
  - `SQLITE_RTREE_INT_ONLY`, endianness (`SQLITE_BYTEORDER`), compiler intrinsics (`GCC_VERSION`, `MSVC_VERSION`).
- **Integration role:** establishes storage format and core traversal/update machinery for RTree module; remainder continues beyond this chunk.

## Cross-cutting risks and study pointers
- **Risks:**
  - Large table-driven logic and manual binary formats (JSONB/RTree node blobs) are sensitive to off-by-one/size accounting errors.
  - Heavy reliance on conditional compilation means behavior varies significantly by build flags.
  - Some checks are debug-only (`assert`, `SQLITE_DEBUG` paths), so release behavior can differ.
- **Study notes:**
  - Trace JSON flow: `jsonParseFuncArg()` → parse/cache → `jsonLookupStep()` edits/extract → `jsonReturnParse()/jsonReturnFromBlob()`.
  - For JSONB internals, focus on header/payload sizing (`jsonbPayloadSize`) and in-place edit growth/shrink (`jsonBlobChangePayloadSize`, `jsonBlobEdit`).
  - For RTree, follow node lifecycle and cursor priority-queue traversal (`rtreeStepToLeaf`) in next chunk(s).
