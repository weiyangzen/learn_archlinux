## Chunk Notes: `sqlite3.c` (bytes `7340032-7602176`)

This chunk spans the tail of `fts3_hash.c`, full tokenizer-related FTS3 modules, most of `fts3_write.c`, and the start of `fts3_snippet.c` inside the SQLite amalgamation.

### 1) `fts3_hash.c` (tail)
- **Purpose**: Internal hash table for FTS3 structures (tokenizer registry, pending terms, etc.).
- **Key symbols**: `fts3Rehash`, `fts3FindElementByHash`, `fts3RemoveElementByHash`, `sqlite3Fts3HashFind`, `sqlite3Fts3HashInsert`.
- **Behavior notes**:
  - Table size is power-of-two; indexing uses bitmask.
  - `sqlite3Fts3HashInsert(..., data==0)` deletes entries.
  - On allocation failure during insert/rehash, API returns input `data` as failure signal.
- **Risks**:
  - Caller must understand nonstandard OOM signaling via returned pointer.
  - Rehash/insert correctness depends on consistent `keyClass` hash/compare function pair.

### 2) `fts3_porter.c`
- **Purpose**: Porter stemming tokenizer implementation for FTS3.
- **Key symbols**:
  - Tokenizer API: `porterCreate/Open/Next/Close/Destroy`, module getter `sqlite3Fts3PorterTokenizerModule`.
  - Stem pipeline helpers: `isVowel/isConsonant`, `m_gt_0/m_eq_1/m_gt_1`, `stem`, `porter_stemmer`, fallback `copy_stemmer`.
- **Configuration/logic**:
  - Compiled only when `!SQLITE_CORE || SQLITE_ENABLE_FTS3`.
  - ASCII-centric stemming; non `[a-zA-Z]` falls back to copy stemmer.
  - Long token truncation heuristic differs for digit-containing vs non-digit tokens.
- **Dependencies**: `sqlite3_malloc/free/realloc64`, `sqlite3_tokenizer` interface.
- **Risks**:
  - Limited Unicode stemming semantics (ASCII fold/stem only).
  - Token boundary logic treats bytes `>=0x80` as token chars.

### 3) `fts3_tokenizer.c`
- **Purpose**: Generic tokenizer registry/access plumbing and tokenizer argument parsing.
- **Key symbols**:
  - SQL function backend: `fts3TokenizerFunc`.
  - Parser helpers: `sqlite3Fts3IsIdChar`, `sqlite3Fts3NextToken`, `sqlite3Fts3InitTokenizer`.
  - Registration: `sqlite3Fts3InitHashTable`.
  - Test-only utilities under `SQLITE_TEST`.
- **Security/enablement**:
  - Pointer-setting form of `fts3_tokenizer(name, ptr)` gated by `SQLITE_DBCONFIG_ENABLE_FTS3_TOKENIZER` or bound parameter checks.
- **Integration role**:
  - Central bridge from SQL-level tokenizer names/args to tokenizer module instances.

### 4) `fts3_tokenizer1.c` (simple tokenizer)
- **Purpose**: Basic tokenizer with configurable ASCII delimiters and lowercase folding.
- **Key symbols**: `simpleCreate/Open/Next/Close/Destroy`, `sqlite3Fts3SimpleTokenizerModule`.
- **Behavior**:
  - Default delimiters are non-ASCII-alnum bytes in `[1,0x7f)`.
  - Optional delimiter string (`argv[1]`) must be ASCII only.
- **Risks**:
  - Explicit TODO: limited UTF-8 case-insensitive handling.
  - Reindex stability concern if delimiter config changes.

### 5) `fts3_tokenize_vtab.c`
- **Purpose**: `fts3tokenize` virtual table exposing tokenizer output as rows.
- **Schema**: `CREATE TABLE x(input, token, start, end, position)`.
- **Key symbols**:
  - Vtab lifecycle: `fts3tokConnectMethod`, `fts3tokDisconnectMethod`, `fts3tokOpen/Close`.
  - Planning/filtering: `fts3tokBestIndexMethod`, `fts3tokFilterMethod`.
  - Row production: `fts3tokNextMethod`, `fts3tokColumnMethod`, `fts3tokRowidMethod`.
- **Integration**:
  - Pulls tokenizer module from shared FTS hash (`fts3tokQueryTokenizer`).
  - Requires `input = ?` constraint for cheap execution path (`idxNum=1`).
- **Risks**:
  - Query without usable `input` equality constraint degrades to high-cost path.

### 6) `fts3_write.c` (major chunk)
- **Purpose**: Core FTS3/FTS4 mutation and segment maintenance engine (insert/update/delete, merge, optimize, rebuild, integrity-check).
- **Important configuration/macros**:
  - `FTS_MAX_APPENDABLE_HEIGHT`, `FTS3_NODE_PADDING`.
  - Incremental read tuning: `FTS3_NODE_CHUNKSIZE`, `FTS3_NODE_CHUNK_THRESHOLD` (runtime-overridable in `SQLITE_TEST`).
  - `FTS_STAT_*` ids, many `SQL_*` statement IDs for shadow tables.
- **Major subsystems/symbols**:
  - Pending term/doclist assembly: `PendingList`, `fts3PendingListAppend*`, `fts3PendingTermsAdd`, `sqlite3Fts3PendingTermsFlush`.
  - Segment readers/writers:
    - Read path: `Fts3SegReader`, `fts3SegReaderNext/FirstDocid/NextDocid`, `sqlite3Fts3ReadBlock`.
    - Write path: `SegmentWriter`, `SegmentNode`, `fts3SegWriterAdd/Flush`, `fts3NodeAddTerm/Write`.
  - Merge operations:
    - Full/level merges: `fts3SegmentMerge`, `fts3PromoteSegments`.
    - Incremental merge: `sqlite3Fts3Incrmerge`, hint persistence (`fts3IncrmergeHintLoad/Store/Push/Pop`), appendable segments.
  - DML path:
    - `sqlite3Fts3UpdateMethod`, `fts3InsertData`, `fts3DeleteByRowid`, `fts3Writelock`.
  - Maintenance commands:
    - `optimize`, `rebuild`, `integrity-check`, `merge=`, `automerge=`, `flush` via `fts3SpecialInsert`.
- **Dependencies**:
  - SQLite VDBE APIs (`sqlite3_prepare_v3`, binds, blob I/O), tokenizer module callbacks, FTS expression/query helpers from other FTS3 files.
- **Key risks/complexities**:
  - Heavy corruption-defense logic (`FTS_CORRUPT_VTAB`) around varints, prefix/suffix lengths, doclist boundaries.
  - Appendable segment bookkeeping is intricate; wrong `start/end/idx` updates can orphan or corrupt segment data.
  - Deferred token/doclist path (`SQLITE_DISABLE_FTS4_DEFERRED` guard) adds memory lifecycle complexity.
  - Many statement-cache paths; reset/bind discipline is critical to avoid stale bindings or lock issues.

### 7) `fts3_snippet.c` (start only)
- **Observed in chunk**: constants for `matchinfo()` format chars and snippet iterator struct declarations begin.
- **Role**: snippet/matchinfo support layer for FTS3 result formatting/scoring metadata.
- **Study note**: full snippet ranking/fragment selection logic is outside this chunk; continue in next chunk for complete behavior.
