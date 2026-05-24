# Research: sources/gaming/wine/libs/xml2/parserInternals.c

Source group: `group-020278-8c5f88a95d0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/xml2/entities.c`

- **Purpose**: Implements XML entity lifecycle and lookup (predefined, DTD/internal/external, parameter), plus entity-safe string encoding and DTD entity serialization.
- **Important symbols/config**
  - Static predefined entities: `xmlEntityLt/Gt/Amp/Quot/Apos`.
  - Core constructors/registrars: `xmlCreateEntity`, `xmlAddEntity`, `xmlAddDocEntity`, `xmlAddDtdEntity`, `xmlNewEntity`.
  - Lookup APIs: `xmlGetPredefinedEntity`, `xmlGetDocEntity`, `xmlGetDtdEntity`, `xmlGetParameterEntity`.
  - Encoding paths: `xmlEncodeEntitiesInternal`, `xmlEncodeAttributeEntities`, `xmlEncodeEntitiesReentrant`, `xmlEncodeSpecialChars`.
  - Feature guards: `LIBXML_TREE_ENABLED` (copy), `LIBXML_OUTPUT_ENABLED` (dump/serialize).
- **Dependencies**: `hash` table APIs for entity tables, `dict` ownership checks, parser/tree types, centralized error APIs (`__xmlSimpleError`, `__xmlRaiseError`).
- **Integration role**: Bridge between parser/DTD state and runtime entity expansion/serialization; also used by output routines and code paths that need XML-safe escaping.
- **Risks**
  - Duplicate entity add returns `NULL` (same as OOM path), so callers can’t distinguish cause.
  - UTF-8 validation in encoding path is conservative and can downgrade bad bytes to numeric refs after emitting errors.
  - Memory ownership is subtle (`dict`-owned names vs heap strings; `owner`/children rules in `xmlFreeEntity`).
- **Study notes**: Track callers of `xmlAddEntity`/`xmlGetDocEntity` in parser code to confirm subset precedence and standalone behavior.

---

## `sources/gaming/wine/libs/xml2/error.c`

- **Purpose**: Centralized error/warning formatting, state capture, callback dispatch, and compatibility shims for legacy parser callbacks.
- **Important symbols/config**
  - Message formatting macro: `XML_GET_VAR_STR` (dynamic `vsnprintf` loop).
  - Main pipeline: `__xmlRaiseError` → updates `xmlError` structs → structured/generic callback routing.
  - Reporting formatter: `xmlReportError` (file/line/domain/level/context caret output).
  - Error state APIs: `xmlGetLastError`, `xmlResetError`, `xmlResetLastError`, `xmlCtxtGetLastError`, `xmlCopyError`.
  - Throttling: `XML_MAX_ERRORS` applied to parser-context errors/warnings.
- **Dependencies**: parser input/context structs, globals (`xmlGenericError*`, `xmlStructuredError*`, `xmlLastError`), memory helpers.
- **Integration role**: Shared backend for parser, validator, entities, I/O, XPath, etc.; normalizes diagnostics across subsystems.
- **Risks**
  - Error suppression after `XML_MAX_ERRORS` may hide later root-cause signals.
  - Global handlers are mutable and require per-thread setup in multithreaded apps.
  - Legacy callback compatibility paths increase branching and maintenance surface.
- **Study notes**: Compare with `globals.c` TLS wrappers to understand when `xmlLastError` and handlers are thread-local vs process-global.

---

## `sources/gaming/wine/libs/xml2/globals.c`

- **Purpose**: Defines libxml global variables and provides thread-local emulation/wrappers for backward-compatible global access.
- **Important symbols/config**
  - `xmlGlobalState` struct holds per-thread copies of legacy globals.
  - TLS/TSD setup: `xmlInitGlobalsInternal`, `xmlGetThreadLocalStorage`, `xmlFreeGlobalState`.
  - Wrapper generation via macros (`XML_GLOBALS_*`, `__xml...()` accessors).
  - Main-thread fast path: `IS_MAIN_THREAD` / `xmlIsMainThreadInternal`.
  - Thread-default setters: `xmlThrDef*` functions guarded by `xmlThrDefMutex`.
- **Dependencies**: threading backends (POSIX/Win32), parser init/cleanup lifecycle, error globals.
- **Integration role**: Compatibility layer so old global APIs still work in threaded builds without rewriting callers.
- **Risks**
  - Platform-specific teardown complexity (notably Win32 static build destructor registration).
  - Heavy reliance on deprecated global defaults can produce non-local behavior.
  - Global default mutation still needs disciplined synchronization by consumers.
- **Study notes**: Map which APIs read thread-default values at context init time (`xmlInitSAXParserCtxt`) versus reading globals dynamically.

---

## `sources/gaming/wine/libs/xml2/hash.c`

- **Purpose**: Core hash-table implementation (open addressing + linear probing + Robin Hood behavior) used widely across libxml.
- **Important symbols/config**
  - Load policy: `MAX_FILL_NUM/MAX_FILL_DENOM` (7/8), `MIN_HASH_SIZE`, `MAX_HASH_SIZE`.
  - Entry metadata: `hashValue` with `MAX_HASH_SIZE` bit set to mark occupied slots.
  - Core internals: `xmlHashValue`, `xmlHashFindEntry`, `xmlHashGrow`, `xmlHashUpdateInternal`, `xmlHashRemoveEntry3`.
  - QName lookup path: `xmlHashQNameValue`, `xmlHashQLookup*`.
  - Dict-backed key storage via `xmlHashCreateDict`.
- **Dependencies**: `xmlDict` for interned key ownership, memory and string helpers.
- **Integration role**: Shared associative container for entities, attributes defaults/specials, and many parser/tree internals.
- **Risks**
  - `xmlHashAddEntry*` uses `-1` for both duplicate-key and allocation failure.
  - Not thread-safe; external synchronization required for shared tables.
  - Deletion/shift logic is correct but complex; regression-prone if modified.
- **Study notes**: Verify call sites that treat add failures as fatal OOM; some may actually be benign duplicate inserts.

---

## `sources/gaming/wine/libs/xml2/libxml.h`

- **Purpose**: Internal compile-time umbrella header for libxml build configuration and portability attributes.
- **Important symbols/config**
  - Large-file macros (`_LARGEFILE_SOURCE`, `_FILE_OFFSET_BITS 64`) must be set before system headers.
  - Includes generated config: `win32config.h`, public version config `xmlversion.h`.
  - Visibility and sanitizer-control macros: `XML_HIDDEN`, `ATTRIBUTE_NO_SANITIZE`, `ATTRIBUTE_NO_SANITIZE_INTEGER`.
  - Default `SYSCONFDIR` fallback.
- **Dependencies**: build system–generated headers and compiler feature detection.
- **Integration role**: Establishes consistent ABI/diagnostic/portability behavior across all C units.
- **Risks**
  - Include-order sensitivity is explicit; violating it can silently alter ABI/IO behavior.
  - Compiler-specific attributes may diverge across toolchains.
- **Study notes**: Keep this header first in translation units; changes here have repo-wide impact.

---

## `sources/gaming/wine/libs/xml2/list.c`

- **Purpose**: Doubly-linked list utility with sentinel node; supports ordered insert/search and generic push/pop/walk operations.
- **Important symbols/config**
  - Internal structs: `_xmlLink`, `_xmlList`.
  - Ordering hooks: `linkCompare` (default pointer compare), `linkDeallocator`.
  - Ordered operations: `xmlListInsert`, `xmlListAppend`, `xmlListSearch`, `xmlListReverseSearch`.
  - Maintenance ops: clear/delete/remove/merge/dup/copy/sort/reverse.
- **Dependencies**: generic error callback and xml memory wrappers.
- **Integration role**: Generic container used by higher-level modules needing lightweight ordered lists with pluggable comparator/deallocator.
- **Risks**
  - Most operations are O(n); `xmlListSize` explicitly rescans.
  - Semantics depend heavily on caller-supplied comparator/deallocator correctness.
  - `xmlListCopy` deletes destination list on insertion failure, which is a strong side effect.
- **Study notes**: Check real call sites for expected ordering semantics; default pointer-order behavior is often surprising if comparator not provided.

---

## `sources/gaming/wine/libs/xml2/parserInternals.c`

- **Purpose**: Core parser-internal utilities: fatal/error helpers, UTF-8 character stepping, input buffer growth/shrink, encoding detection/switching, parser/input context lifecycle.
- **Important symbols/config**
  - Error helpers: `xmlErrMemory`, `xmlFatalErr`, `__xmlErrEncoding`, `xmlErrEncodingInt`.
  - Input management: `xmlParserGrow`, `xmlParserShrink`, `xmlHaltParser`, stream constructors/free.
  - Encoding path: `xmlDetectEncoding`, `xmlSwitchEncoding`, `xmlSwitchInputEncoding`, `xmlSetDeclaredEncoding`, `xmlGetActualEncoding`.
  - Context init/free: `xmlInitSAXParserCtxt`, `xmlNewSAXParserCtxt`, `xmlFreeParserCtxt`.
  - Safety default: `XML_MAX_AMPLIFICATION_DEFAULT` assigned to `ctxt->maxAmpl`.
- **Dependencies**: parser/tree/entities/encoding/io/URI/dict subsystems, private buffer/encoding/error helpers.
- **Integration role**: Foundational runtime for parser.c/html parser behavior; orchestrates how bytes become parsed nodes while preserving diagnostics and limits.
- **Risks**
  - Many deprecated-but-public internals remain callable, increasing compatibility burden.
  - Encoding switching mid-parse has caveats and partial recovery behavior.
  - Some legacy APIs have side effects (e.g., `xmlCurrentChar` CR handling advances cursor in specific cases).
- **Study notes**: Follow parser state flags (`disableSAX`, `instate`, `XML_INPUT_*`) across parser.c to understand hard-stop vs recoverable paths and encoding mismatch warnings.

