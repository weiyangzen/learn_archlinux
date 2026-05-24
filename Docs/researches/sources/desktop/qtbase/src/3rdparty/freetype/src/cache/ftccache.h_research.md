# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftccache.h

Source group: `group-013922-eca9e37a4dea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcache.c`
- **Purpose**: Single-object build aggregator for FreeType cache subsystem (`FT_MAKE_OPTION_SINGLE_OBJECT`), pulling all cache implementation `.c` files into one translation unit.
- **Important symbols/config**: `FT_MAKE_OPTION_SINGLE_OBJECT`; includes `ftcbasic.c`, `ftccache.c`, `ftccmap.c`, `ftcglyph.c`, `ftcimage.c`, `ftcmanag.c`, `ftcmru.c`, `ftcsbits.c`.
- **Dependencies**: Relies on each included source’s internal/static symbols being compatible in unified compile mode.
- **Integration role**: Used by `rules.mk` single-build target (`ftcache.$O`).
- **Risks**: ODR/static symbol collisions are avoided only if included files are designed for this pattern (they are); compile-time differences between single and multi object modes can hide bugs.
- **Study notes**: Compare behavior with multi-object build if diagnosing weird link/runtime differences.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcbasic.c`
- **Purpose**: Public-facing “basic” cache API implementation for image glyph cache and small bitmap cache (`FTC_ImageCache_*`, `FTC_SBitCache_*`).
- **Important symbols/config**:
  - Attribute/query/family structs: `FTC_BasicAttrRec`, `FTC_BasicQueryRec`, `FTC_BasicFamilyRec`.
  - Hash/compare macros: `FTC_BASIC_ATTR_COMPARE`, `FTC_BASIC_ATTR_HASH`.
  - Family callbacks: `ftc_basic_family_compare/init/get_count/load_bitmap/load_glyph`.
  - Cache class objects: `ftc_basic_image_cache_class`, `ftc_basic_sbit_cache_class`.
  - Public API: `FTC_ImageCache_New/Lookup/LookupScaler`, `FTC_SBitCache_New/Lookup/LookupScaler`.
- **Dependencies**: `ftcglyph.h`, `ftcimage.h`, `ftcsbits.h`, manager lookups (`FTC_Manager_LookupFace/Size`), core FreeType load/render (`FT_Load_Glyph`, `FT_Get_Glyph`).
- **Integration role**: Bridges public `ftcache.h` APIs to generic cache infrastructure (`FTC_GCache`, family MRU + node hash lookup).
- **Risks**:
  - `load_flags` narrowing to `FT_Int32` (explicit warning on wide `FT_ULong` systems).
  - Face removal path depends on `ftc_basic_gnode_compare_faceid` calling `FTC_GNode_UnselectFamily` to prevent stale matches.
  - Accepts only bitmap/outline/SVG glyph formats in image cache load path.
- **Study notes**: Track query construction + hash computation paths; they are critical for cache hit correctness.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftccache.c`
- **Purpose**: Core internal cache engine: hash buckets, node insertion/removal, lookup, resizing, and manager-level node lifecycle hooks.
- **Important symbols/config**:
  - Hash load constants: `FTC_HASH_MAX_LOAD`, `FTC_HASH_MIN_LOAD`, `FTC_HASH_INITIAL_SIZE`.
  - MRU helpers: `ftc_node_mru_link/unlink/up`.
  - Hash helpers: `ftc_get_top_node_for_hash`, `ftc_node_hash_link/unlink`, `ftc_cache_resize`.
  - Lifecycle: `ftc_node_destroy`, `ftc_cache_init/done`, `FTC_Cache_NewNode`, `FTC_Cache_Lookup`, `FTC_Cache_RemoveFaceID`.
- **Dependencies**: `ftcmanag.h` (manager state/flush/compress), `ftccache.h` class callbacks (`node_new`, `node_compare`, `node_weight`, etc.).
- **Integration role**: Generic backend used by cmap/image/sbit cache classes.
- **Risks**:
  - Resize failures intentionally degrade performance, not correctness.
  - Lookup comparator may mutate lists (`list_changed` contract); callers must re-find bucket position correctly.
  - Weight/accounting correctness is essential for eviction behavior.
- **Study notes**: Linear-hash style `p/mask/slack` mechanics are central; read with `FTC_NODE_TOP_FOR_HASH` macro in header.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftccache.h`
- **Purpose**: Internal cache interface/spec: node/cache structs, callback types, lookup and retry macros.
- **Important symbols/config**:
  - `FTC_NodeRec`, `FTC_CacheRec`, `FTC_CacheClassRec`.
  - Hash accessor macro/function: `FTC_NODE_TOP_FOR_HASH`.
  - Inline lookup macro family: `FTC_CACHE_LOOKUP_CMP`.
  - OOM retry macros: `FTC_CACHE_TRYLOOP`, `FTC_CACHE_TRYLOOP_END`.
- **Dependencies**: `ftcmru.h`, FreeType internal types/macros.
- **Integration role**: Contract layer for all concrete caches and manager.
- **Risks**:
  - Macro-heavy control flow is error-prone when extending.
  - `FTC_CACHE_TRYLOOP_END` mutates optional `list_changed`; misuse can desync lookup state.
- **Study notes**: Understand macro and non-macro (`#ifndef FTC_INLINE`) codepaths; they are logically equivalent but differ in debugging ergonomics.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftccback.h`
- **Purpose**: Declares cache subsystem callback implementations shared across modules.
- **Important symbols/config**: Prototypes for inode/snode/gnode compare/new/free/weight and cache init/done helpers.
- **Dependencies**: `ftcache.h`, `ftccache.h`.
- **Integration role**: Cross-module internal API glue; avoids circular declaration issues.
- **Risks**: Signature mismatch would break callback dispatch at compile time; behavior coupling is implicit.
- **Study notes**: Use as callback map when tracing class structs in `ftcbasic.c`/`ftccmap.c`.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftccmap.c`
- **Purpose**: Character-code to glyph-index cache (`FTC_CMapCache_*`) with fixed-size character ranges per node.
- **Important symbols/config**:
  - Node granularity: `FTC_CMAP_INDICES_MAX` (128 codepoints/node).
  - Hash macro: `FTC_CMAP_HASH(faceid, index, charcode)`.
  - Node/query structs: `FTC_CMapNodeRec`, `FTC_CMapQueryRec`.
  - Unknown sentinel: `FTC_CMAP_UNKNOWN`.
  - Public API: `FTC_CMapCache_New`, `FTC_CMapCache_Lookup`.
- **Dependencies**: Generic cache backend (`FTC_Cache_Lookup`), manager face lookup, `FT_Get_Char_Index`.
- **Integration role**: Fast charmap lookup layer above face/charmap operations.
- **Risks**:
  - Stores glyph indices as `FT_UInt16`; potential truncation for very large glyph IDs.
  - Temporarily switches `face->charmap` unless caller uses negative `cmap_index` convention.
  - Defensive bounds check notes “rogue clients”; returns 0 on inconsistency.
- **Study notes**: The negative `cmap_index` behavior is a subtle API contract worth remembering.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcerror.h`
- **Purpose**: Error namespace binding for cache subsystem.
- **Important symbols/config**: `FT_ERR_PREFIX` set to `FTC_Err_`, base module `FT_Mod_Err_Cache`, then includes `fterrors.h`.
- **Dependencies**: FreeType module error system.
- **Integration role**: Makes `FT_THROW(...)`/error enums map to cache-module-specific codes.
- **Risks**: Macro redefinition order matters.
- **Study notes**: Pure configuration header; no runtime logic.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcglyph.c`
- **Purpose**: Abstract glyph-cache core (`FTC_GCache`) and family/node lifecycle helpers.
- **Important symbols/config**:
  - Node lifecycle: `FTC_GNode_Init`, `FTC_GNode_UnselectFamily`, `FTC_GNode_Done`.
  - Generic compare: `ftc_gnode_compare`.
  - Cache init/done/new: `ftc_gcache_init`, `ftc_gcache_done`, `FTC_GCache_New`, `FTC_GCache_Lookup`.
- **Dependencies**: `ftcglyph.h`, `ftccache` backend, MRU family list APIs.
- **Integration role**: Shared abstraction for image and sbit caches.
- **Risks**:
  - Family `num_nodes` refcount balancing is critical (temporary increments around lookup for OOM safety).
  - Face-id removal flows rely on `UnselectFamily` to avoid stale family references.
- **Study notes**: Follow `FTC_GCACHE_LOOKUP_CMP` macro in header to see hot-path equivalent.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcglyph.h`
- **Purpose**: Specification for abstract glyph cache and extension contracts.
- **Important symbols/config**:
  - Core structs: `FTC_FamilyRec`, `FTC_GNodeRec`, `FTC_GQueryRec`, `FTC_GCacheRec`, `FTC_GCacheClassRec`.
  - Macros: `FTC_FAMILY_FREE`, `FTC_GCACHE_LOOKUP_CMP`, `FTC_CACHE_GCACHE_CLASS`.
  - Extension API expectations documented in comments.
- **Dependencies**: `ftcmanag.h`, `ftccache.h` indirectly.
- **Integration role**: Base interface for cache variants (image/sbit/custom).
- **Risks**: Extension implementors must honor required calls (`FTC_GNode_Init/Done`, compare/remove semantics) or memory/reference bugs occur.
- **Study notes**: Header comments are effectively design documentation for custom cache authors.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcimage.c`
- **Purpose**: Concrete glyph-image node handling (`FTC_INode`) for one `FT_Glyph` per node.
- **Important symbols/config**:
  - Node ops: `ftc_inode_free`, `FTC_INode_Free`, `FTC_INode_New`, `ftc_inode_new`.
  - Weight calc: `ftc_inode_weight` (bitmap/outline-specific memory accounting).
- **Dependencies**: `ftcimage.h`, `ftcglyph` lifecycle, family load callback (`family_load_glyph`), `FT_Done_Glyph`.
- **Integration role**: Used by basic image cache class in `ftcbasic.c`.
- **Risks**:
  - Weight for non-bitmap/non-outline formats defaults to node-only overhead, which may under-account newer glyph formats.
  - On load failure, cleanup path must preserve family counts correctly (handled via `FTC_INode_Free`).
- **Study notes**: Weight accuracy directly impacts eviction fairness.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcimage.h`
- **Purpose**: Spec for generic image cache node/class (`FTC_INode`, `FTC_IFamilyClass`).
- **Important symbols/config**:
  - Struct `FTC_INodeRec` storing `FT_Glyph`.
  - Callback type `FTC_IFamily_LoadGlyphFunc`.
  - Access macros `FTC_CACHE_IFAMILY_CLASS`.
- **Dependencies**: `ftcache.h`, `ftcglyph.h`.
- **Integration role**: Contract used by `ftcimage.c` and image-cache classes.
- **Risks**: Family callback must produce glyph ownership compatible with `FT_Done_Glyph`.
- **Study notes**: Minimal but central for class wiring in `ftcbasic.c`.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcmanag.c`
- **Purpose**: Cache manager implementation: face/size MRUs, cache registration, global node LRU, eviction/flush/reset/remove APIs.
- **Important symbols/config**:
  - Size helpers: `ftc_scaler_lookup_size`, `ftc_size_node_*`, `FTC_Manager_LookupSize`.
  - Face helpers: `ftc_face_node_*`, `FTC_Manager_LookupFace`.
  - Manager lifecycle: `FTC_Manager_New/Done/Reset`.
  - Eviction/maintenance: `FTC_Manager_Compress`, `FTC_Manager_FlushN`, `FTC_Manager_RemoveFaceID`, `FTC_Node_Unref`.
  - Registration: `FTC_Manager_RegisterCache`.
- **Dependencies**: FreeType size/face APIs (`FT_New_Size`, `FT_Set_*_Size`, `FT_Done_Face`), cache backend (`ftc_node_destroy`, `FTC_Cache_RemoveFaceID`).
- **Integration role**: Central orchestrator shared by all cache classes and public API entry points.
- **Risks**:
  - Caller-supplied face requester correctness is foundational.
  - Refcount misuse (`FTC_Node_Unref` discipline) can pin nodes or cause premature eviction.
  - Explicit warning around `cache->index` assignment: corruption risk if wrong.
- **Study notes**: Start debugging cache memory issues from `cur_weight/max_weight` and global `nodes_list` flow.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcmanag.h`
- **Purpose**: Manager spec and shared scaler/hash utilities.
- **Important symbols/config**:
  - Defaults: `FTC_MAX_FACES_DEFAULT`, `FTC_MAX_SIZES_DEFAULT`, `FTC_MAX_BYTES_DEFAULT`, `FTC_MAX_CACHES`.
  - `FTC_ManagerRec` fields (global state).
  - Internal APIs: `FTC_Manager_Compress`, `FTC_Manager_FlushN`, `FTC_Manager_RegisterCache`.
  - Macros: `FTC_SCALER_COMPARE`, `FTC_SCALER_HASH`.
- **Dependencies**: `ftcache.h`, `ftcmru.h`, `ftccache.h`.
- **Integration role**: Shared contract between manager and cache implementations.
- **Risks**: Any change in scaler compare/hash semantics affects hit rate and correctness across multiple caches.
- **Study notes**: Compare with `ftcbasic` attribute hashing to understand end-to-end keying.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcmru.c`
- **Purpose**: Generic MRU list implementation used for faces, sizes, and families.
- **Important symbols/config**:
  - Node ops: `FTC_MruNode_Prepend/Up/Remove`.
  - List lifecycle: `FTC_MruList_Init/Reset/Done`.
  - Lookup/create/remove: `FTC_MruList_Find/New/Lookup/Remove/RemoveSelection`.
- **Dependencies**: `ftcmru.h`, memory alloc/free from FreeType internals.
- **Integration role**: Reusable list primitive underpinning multiple cache layers.
- **Risks**:
  - Circular-list invariants are critical; debug builds call `exit(2)` on invariant violations.
  - Eviction on `max_nodes` in `FTC_MruList_New` can run node destructors during insert.
- **Study notes**: Understand this file first for MRU behavior before reading cache manager logic.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcmru.h`
- **Purpose**: MRU list specification plus inline lookup macro path.
- **Important symbols/config**:
  - Compile switch: defines `FTC_INLINE` (enables macro inlining across subsystem).
  - Types/classes: `FTC_MruNodeRec`, `FTC_MruListRec`, callback typedefs.
  - Macros: `FTC_MRULIST_LOOKUP_CMP`, `FTC_MRULIST_LOOKUP`, `FTC_MRULIST_LOOP`.
- **Dependencies**: FreeType core headers/macros.
- **Integration role**: Performance-critical abstraction used everywhere cache lookup happens.
- **Risks**:
  - Macro control flow (`goto` labels internal to macro) complicates debugging/maintenance.
  - `FTC_INLINE` changes whether function bodies are compiled or macro-expanded.
- **Study notes**: Trace one lookup both macro-expanded and non-inline variant to build confidence.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcsbits.c`
- **Purpose**: Small-bitmap node implementation (`FTC_SNode`) storing up to 16 sbits and on-demand bitmap loading.
- **Important symbols/config**:
  - Bitmap copy helper: `ftc_sbit_copy_bitmap`.
  - Node ops: `ftc_snode_free`, `FTC_SNode_New`, `ftc_snode_new`, `ftc_snode_weight`, `ftc_snode_compare`.
  - Loader: `ftc_snode_load` with sentinel unavailable marker (`width=255`, `height=0`, `buffer=NULL`).
- **Dependencies**: `ftcsbits.h`, glyph family callbacks, manager for face/size lookup, OOM retry macros from `ftccache.h`.
- **Integration role**: Backing storage/logic for `FTC_SBitCache_*` API in `ftcbasic.c`.
- **Risks**:
  - Packed field bounds checks (8/16-bit limits) intentionally discard oversized glyphs.
  - Lazy load inside compare path requires node locking (`ref_count++`) and retry-loop correctness.
  - Non-OOM glyph load failures are masked as “unavailable”, potentially hiding source-font issues.
- **Study notes**: The compare-time lazy loading + OOM retry pattern is a key design idiom reused in custom caches.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/ftcsbits.h`
- **Purpose**: Specification for small-bitmap cache node/class.
- **Important symbols/config**:
  - `FTC_SBIT_ITEMS_PER_NODE` = 16.
  - `FTC_SNodeRec` (range node + `FTC_SBitRec[16]`).
  - Family callback types: `FTC_SFamily_GetCountFunc`, `FTC_SFamily_LoadGlyphFunc`.
- **Dependencies**: `ftcache.h`, `ftcglyph.h`.
- **Integration role**: Contract for `ftcsbits.c` and sbit family class wiring in `ftcbasic.c`.
- **Risks**: Node granularity (16 glyphs) affects hash distribution and memory/perf tradeoffs.
- **Study notes**: Hashing in `ftcbasic.c` intentionally uses `gindex / FTC_SBIT_ITEMS_PER_NODE` to align with this layout.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/cache/rules.mk`
- **Purpose**: Build rules for cache module in FreeType’s make-based build system.
- **Important symbols/config**:
  - Source lists: `CACHE_DRV_SRC`, headers `CACHE_DRV_H`.
  - Build modes: multi-object (`CACHE_DRV_OBJ_M`) vs single-object (`CACHE_DRV_OBJ_S`, source `ftcache.c`).
  - Compiler flags: `CACHE_COMPILE` with include path to cache dir.
  - Appends to global driver object lists: `DRV_OBJS_S`, `DRV_OBJS_M`.
- **Dependencies**: Global make variables (`SRC_DIR`, `OBJ_DIR`, `FT_CFLAGS`, etc.).
- **Integration role**: Ensures cache subsystem is compiled and linked in both build modes.
- **Risks**: Divergence between single vs multi object targets can expose mode-specific bugs; stale source list breaks builds.
- **Study notes**: Useful when validating whether a change is visible in both aggregation and per-file compilation paths.

