# Research: sources/security/openssl/crypto/property/property_string.c

Source group: `group-026905-c1f6b4b410c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/property/README.md`
- **Purpose:** Design note for OpenSSL property-based algorithm selection (provider implementations selected by parsed property definitions + queries).
- **Important symbols/configuration:** Assumptions emphasize rare definition updates, frequent repeated queries, string-to-index intern pool, sorted property lists, and query-result caching with invalidation on provider/global-property change.
- **Dependencies:** Refers to `property_lock.c`, `property_string.c`, `property_parse.c`, `property.c`, `defn_cache.c`.
- **Integration role:** Architectural contract for the subsystem; explains why parsing, interning, caching, and lock strategy are split across files.
- **Risks:** Cache invalidation correctness is central; stale cache entries would select wrong implementations. Space/perf assumptions may degrade if query diversity is very high.
- **Study notes:** Treat this as the subsystem’s intent document; code choices in later files map directly to these stated assumptions.

## FILE: `sources/security/openssl/crypto/property/build.info`
- **Purpose:** Build wiring for property subsystem sources.
- **Important symbols/configuration:**  
  - `$COMMON=property_string.c property_parse.c property_query.c property.c defn_cache.c`  
  - Added to both `../../libcrypto` and `../../providers/libfips.a` (with `property_err.c` only for libcrypto target line shown).
- **Dependencies:** OpenSSL build system variables/targets.
- **Integration role:** Ensures same core property logic is compiled into both libcrypto and FIPS provider library.
- **Risks:** Divergence risk if COMMON list changes inconsistently across targets; duplicated inclusion footprint implications for FIPS/non-FIPS behavior.
- **Study notes:** This file is the source-of-truth for which property modules are shared across runtime domains.

## FILE: `sources/security/openssl/crypto/property/defn_cache.c`
- **Purpose:** Cache parsed property definition lists keyed by original property definition string.
- **Important symbols/configuration:** `PROPERTY_DEFN_ELEM`, `lh_PROPERTY_DEFN_ELEM_*`, `ossl_prop_defn_get`, `ossl_prop_defn_set`; contiguous allocation stores key string in `body[]`.
- **Dependencies:** `openssl/lhash`, `ossl_lib_ctx_get_data(...OSSL_LIB_CTX_PROPERTY_DEFN_INDEX)`, property free/parse types from internal headers.
- **Integration role:** Called by method-store add path to deduplicate repeated property definition parsing.
- **Risks:** No GC except full shutdown; unbounded growth if many unique definition strings. Correctness depends on external lock discipline (functions assume write lock for mutation).
- **Study notes:** `ossl_prop_defn_set` can replace caller-owned parsed list with canonical cached pointer, so ownership/ref semantics matter when auditing memory safety.

## FILE: `sources/security/openssl/crypto/property/property.c`
- **Purpose:** Core method store for algorithm implementations, provider/property-aware fetch, and query cache management.
- **Important symbols/configuration:**  
  - Sharded store: `NUM_SHARDS` (default 4), cache size `CACHE_SIZE` (512), flush threshold `CACHE_SIZE / NUM_SHARDS`.  
  - Data structures: `METHOD`, `IMPLEMENTATION`, `ALGORITHM`, `QUERY`, `STORED_ALGORITHMS`, `OSSL_METHOD_STORE`, `OSSL_GLOBAL_PROPERTIES`.  
  - APIs: `ossl_method_store_add/remove/fetch/do_all`, cache `get/set/flush`, provider-wide removal, global property getters.  
  - Key constraints: `MAX_PROP_QUERY 4096`; optional VLA use via `ALLOW_VLA`.
- **Dependencies:** provider internals, property parse/match APIs, sparse array, hash table (`internal/hashtable.h`), threading locks, tracing, libctx data.
- **Integration role:** Runtime selection engine between multiple provider implementations for same algorithm id; bridges registration, query evaluation, and fast cached fetch.
- **Risks:**  
  - Concurrency complexity (read/write locks + post-insert path after releasing read lock).  
  - Cache culling is heuristic/random, not exact LRU; potential performance variability.  
  - Provider pointer participates in cache key; provider lifecycle assumptions must hold.  
  - VLA path guarded by max length but still stack-pressure sensitive.
- **Study notes:** Fetch path merges per-call query with global properties, then scores candidates via `ossl_property_match_count`; optional clauses trigger best-score search instead of first-match fast path.

## FILE: `sources/security/openssl/crypto/property/property_err.c`
- **Purpose:** Generated error-string registration for property parser/subsystem.
- **Important symbols/configuration:** `PROP_str_reasons[]`, `ossl_err_load_PROP_strings()`, `#ifndef OPENSSL_NO_ERR`.
- **Dependencies:** OpenSSL error framework (`ERR_*`), `internal/propertyerr.h`.
- **Integration role:** Human-readable diagnostics for parse/validation failures.
- **Risks:** Generated file; manual edits are lost. Missing load call would reduce diagnosability.
- **Study notes:** Error reasons map directly to parser checks in `property_parse.c` (identifier, digits, delimiters, trailing chars, etc.).

## FILE: `sources/security/openssl/crypto/property/property_local.h`
- **Purpose:** Internal shared definitions for property subsystem structures and internal function prototypes.
- **Important symbols/configuration:**  
  - `OSSL_PROPERTY_IDX`, `OSSL_PROPERTY_OPER` (`EQ`, `NE`, `OVERRIDE`).  
  - `ossl_property_definition_st` and `ossl_property_list_st` layout (including `optional` and `has_optional` bitfields).  
  - Boolean sentinel indices: `OSSL_PROPERTY_TRUE=1`, `OSSL_PROPERTY_FALSE=2`.
- **Dependencies:** `internal/property.h`, libctx/property string and cache APIs.
- **Integration role:** Contract between parser, query helpers, string intern table, and method store.
- **Risks:** Struct layout is foundational; mismatches would break parse/match/cache behavior.
- **Study notes:** True/false index constants are tightly coupled to initialization ordering in parse init code.

## FILE: `sources/security/openssl/crypto/property/property_parse.c`
- **Purpose:** Parse property definition/query strings, build normalized property lists, compare/merge, and serialize lists back to strings.
- **Important symbols/configuration:**  
  - Parsing helpers: `parse_name/value/number/hex/oct/string/unquoted`.  
  - Main APIs: `ossl_parse_property`, `ossl_parse_query`, `ossl_property_match_count`, `ossl_property_merge`, `ossl_property_list_to_string`, `ossl_property_parse_init`.  
  - Reserved predefined names (`provider`, `version`, `fips`, `output`, `input`, `structure`).  
  - Booleans pre-populated as `"yes"` then `"no"` to enforce index mapping.
- **Dependencies:** property string intern APIs, ERR subsystem, OpenSSL ctype/numbers helpers.
- **Integration role:** Converts external text policies into compact sorted integer-indexed forms used everywhere else.
- **Risks:**  
  - Hard limits (name 100 chars, value 1000 chars) and strict grammar can reject unexpected inputs.  
  - Duplicate property names are parse errors.  
  - Query parsing can mark undefined values (`OSSL_PROPERTY_TYPE_VALUE_UNDEFINED`) with special matching semantics.
- **Study notes:** Matching is linear over sorted lists and returns count or `-1`; optional clauses only affect scoring, not mandatory validity.

## FILE: `sources/security/openssl/crypto/property/property_query.c`
- **Purpose:** Read/query helpers over parsed property lists.
- **Important symbols/configuration:** `ossl_property_find_property`, `ossl_property_get_type`, string/number getters, `ossl_property_has_optional`, `ossl_property_is_enabled`.
- **Dependencies:** `ossl_bsearch`, property name/value index conversion, local struct definitions.
- **Integration role:** Utility layer for consumers needing targeted property inspection without reimplementing list traversal.
- **Risks:** Name lookup depends on existing interned name (`create=0`); unknown names silently return not found.
- **Study notes:** `ossl_property_is_enabled` explicitly excludes optional and override clauses, and interprets boolean-like string semantics.

## FILE: `sources/security/openssl/crypto/property/property_string.c`
- **Purpose:** Intern table for property names and string values, mapping strings to small stable indices (and reverse lookup).
- **Important symbols/configuration:**  
  - `PROPERTY_STRING_DATA` with separate name/value hash tables and counters.  
  - API: `ossl_property_name`, `ossl_property_value`, `ossl_property_name_str`, `ossl_property_value_str`.  
  - Locking: read-then-upgrade-to-write pattern for create path.
- **Dependencies:** OpenSSL lhash, thread locks, libctx data index `OSSL_LIB_CTX_PROPERTY_STRING_INDEX`.
- **Integration role:** Core normalization primitive enabling integer-based compare/sort across parser, matcher, and caches.
- **Risks:**  
  - Index growth is monotonic; no deletion/compaction.  
  - In `OPENSSL_SMALL_FOOTPRINT`, reverse lookup is linear scan (`doall_arg`), impacting lookup cost.  
  - Correctness depends on lock and error-path handling during insertion/index rollback.
- **Study notes:** Non-small-footprint mode stores parallel string stacks for O(1)-style reverse lookup by `idx-1`; creation path carefully rechecks under write lock to avoid duplicate inserts.

