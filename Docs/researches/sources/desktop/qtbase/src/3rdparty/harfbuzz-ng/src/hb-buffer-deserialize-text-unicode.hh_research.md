# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-buffer-deserialize-text-unicode.hh

Source group: `group-013960-bf4300e90986`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-ltag-table.hh`
- **Purpose:** Defines AAT `ltag` table structures for mapping language-tag records to `hb_language_t`.
- **Important symbols/config:** `HB_AAT_TAG_ltag`, `AAT::FTStringRange` (offset+length), `AAT::ltag` (`version`, `flags`, `tagRanges`), `get_language()`, `sanitize()`.
- **Dependencies:** `hb-open-type.hh`, OT integer/array wrapper types, sanitize framework (`hb_sanitize_context_t`, `hb_barrier`).
- **Integration role:** Used during AAT font parsing to resolve language strings from the font table.
- **Risks:** Pointer/offset arithmetic on untrusted font data; mitigated by `sanitize()` checks and version gate (`version >= 1`).
- **Study notes:** Trace how `NNOffset16To` and `Array32Of` behave, then follow callers that consume `ltag::get_language()`.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-map.cc`
- **Purpose:** Implements AAT feature map building from HarfBuzz feature requests into per-range compiled chain flags.
- **Important symbols/config:** `hb_aat_map_builder_t::add_feature`, `compile`; special handling for `aalt`; fallback for deprecated small-caps mapping; event sweep over feature start/end.
- **Dependencies:** `hb-aat-map.hh`, `hb-aat-layout.hh`, `hb-aat-layout-feat-table.hh`, face feat table APIs.
- **Integration role:** Bridge between user feature tags and executable AAT shaping configuration.
- **Risks:** Subtle range/event ordering and duplicate-merge semantics (exclusive vs non-exclusive selectors); off-by-one adjusted at end (`cluster_last = HB_FEATURE_GLOBAL_END`).
- **Study notes:** Validate sweep-line logic with overlapping feature ranges and nonexclusive selector pairs (`setting & ~1` behavior).

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat-map.hh`
- **Purpose:** Declares AAT map storage and builder data model.
- **Important symbols/config:** `hb_aat_map_t::chain_flags`, `range_flags_t`; builder internals `feature_info_t`, `feature_range_t`, `feature_event_t`, comparator logic.
- **Dependencies:** `hb.hh` and AAT layout enum types.
- **Integration role:** Shared contract between feature collection and AAT layout map compiler.
- **Risks:** Comparator consistency is critical for stable sort/lookup/remove behavior; `seq` used to preserve order.
- **Study notes:** Read `feature_info_t::cmp` overloads carefully; one is full ordering, one compares type+setting for lookup.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-aat.h`
- **Purpose:** Public umbrella header for AAT APIs.
- **Important symbols/config:** Include guard discipline with `HB_AAT_H_IN`; includes `hb.h` and `hb-aat-layout.h`.
- **Dependencies:** Public HarfBuzz C headers only.
- **Integration role:** Entry point users include for AAT shaping API surface.
- **Risks:** Minimal; mostly layering/visibility control.
- **Study notes:** Treat as API boundary marker, not implementation logic.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-algs.hh`
- **Purpose:** Core utility/algorithm header: bit flags, endian wrappers, hashing, function objects, sort/search, bit hacks, overflow checks, scope guard, numeric helpers.
- **Important symbols/config:** `HBInt/HBFloat`, `HB_FAST_NUM_ACCESS`, `fasthash32/64`, `hb_hash`, `hb_invoke`, `hb_array` helpers, `hb_bsearch_impl`, `hb_popcount/hb_ctz/hb_bit_storage`, `HB_SCOPE_GUARD`.
- **Dependencies:** `hb.hh`, meta/null/number helpers, STL `<algorithm>`, `<functional>`, etc.
- **Integration role:** Foundational infrastructure used pervasively across shaping, parsing, and containers.
- **Risks:** Performance/portability macros are compiler-sensitive; UB-avoidance relies on careful guards (alignment, shift width, zero-length memcpy wrappers).
- **Study notes:** Focus on compile-time dispatch patterns (`hb_priority`, `HB_AUTO_RETURN`) and fallback paths when builtins are unavailable.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-alloc-pool.hh`
- **Purpose:** Simple pool allocator for persistent small/medium allocations.
- **Important symbols/config:** `hb_alloc_pool_t`, `ChunkSize`, `alloc(size, alignment)`, big-chunk separate allocation path, `discard()` tail-reclaim.
- **Dependencies:** `hb-vector.hh`, `hb_array_t`.
- **Integration role:** Reduces allocator churn in internal workloads that do many small allocations.
- **Risks:** Not thread-safe; coarse lifetime management; alignment assumptions capped at `2*sizeof(void*)`.
- **Study notes:** Understand the “swap-back previous chunk” step after big allocations to preserve fast-path locality for small allocations.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-array.hh`
- **Purpose:** Generic array/sorted-array wrapper with iterator support, search/sort helpers, subviews, serialization copy/sanitize helpers.
- **Important symbols/config:** `hb_array_t`, `hb_sorted_array_t`, `lfind/bfind`, `qsort` overloads, `sub_array`, `as<T>()`, specialized `hash()` for byte arrays.
- **Dependencies:** `hb.hh`, `hb-algs.hh`, iter/null infra, STL sort.
- **Integration role:** Core container primitive used across most HarfBuzz internals.
- **Risks:** Lightweight view semantics can outlive backing storage if misused; compare/search correctness depends on `cmp` conventions.
- **Study notes:** Distinguish mutable owning vectors from non-owning `hb_array_t` slices; this file provides view-like mechanics, not ownership.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-atomic.hh`
- **Purpose:** Portable atomic abstraction over compiler intrinsics, std::atomic, or single-thread fallbacks.
- **Important symbols/config:** macro-selected backends, `hb_atomic_t<T>` and `hb_atomic_t<T*>`, memory barriers, `hb_barrier()`.
- **Dependencies:** `hb.hh`, `hb-meta.hh`; optional `<atomic>`.
- **Integration role:** Enables lock-free refcount/cache fields and thread-safe publication in multi-thread builds.
- **Risks:** Build-configuration-dependent memory ordering; fallback non-MT mode removes atomic guarantees.
- **Study notes:** Track which backend path your build uses (`__ATOMIC_*`, STL, or fallback), then verify acquire/release semantics at callsites.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-bimap.hh`
- **Purpose:** Bi-directional map utilities (`lhs->rhs` and `rhs->lhs`) plus incremental variant assigning rhs IDs.
- **Important symbols/config:** `hb_bimap_t`, `hb_inc_bimap_t`, `set/del/get/backward`, `add/skip/sort/identity`.
- **Dependencies:** `hb-map.hh`, `hb_vector_t`.
- **Integration role:** Used where reversible codepoint/index mappings are needed (e.g., remapping phases).
- **Risks:** Consistency must be maintained on partial failures; code attempts rollback on back-map insertion failure.
- **Study notes:** Compare regular vs incremental bimap lifecycle; incremental uses vector index as generated RHS.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-bit-page.hh`
- **Purpose:** Fixed-size (512-bit) page bitset with population caching and set/range/iteration primitives.
- **Important symbols/config:** `hb_vector_size_t`, `hb_bit_page_t`, `add_range/del_range`, `write/write_inverted`, `next/previous`, `PAGE_BITS_LOG_2=9`.
- **Dependencies:** `hb.hh`, bitwise function objects/popcount helpers.
- **Integration role:** Building block for scalable sparse set structures (`hb_bit_set_t` pages).
- **Risks:** Bit arithmetic edge cases (shift bounds, mask construction) and cached population invalidation correctness.
- **Study notes:** Understand local-page coordinates vs global codepoints; this file only handles low 9-bit page domain.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-bit-set-invertible.hh`
- **Purpose:** Wraps `hb_bit_set_t` with inversion semantics (represent complement sets efficiently).
- **Important symbols/config:** `inverted` flag, overridden `add/del/get`, set ops (`union_`, `intersect`, `subtract`, `symmetric_difference`), inverted iter/next logic.
- **Dependencies:** `hb-bit-set.hh`.
- **Integration role:** Supports algorithms where “all except X” sets are natural without materializing universe.
- **Risks:** Complement logic is subtle; population and range iteration can be tricky near `INVALID` boundary.
- **Study notes:** Verify truth tables for set operations when inversion bits differ; code branches encode De Morgan variants.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-bit-set.hh`
- **Purpose:** Sparse scalable codepoint set using sorted page map + page storage.
- **Important symbols/config:** `page_map_t{major,index}`, `pages`, `page_for()`, `add/del/range`, `process_` bulk boolean ops, `next_many` and inverted export.
- **Dependencies:** `hb-bit-page.hh`, vectors/sorted-vectors, atomics for lookup cache.
- **Integration role:** Core set implementation used broadly in shaping, Unicode coverage, feature filtering.
- **Risks:** Complex compaction/resize paths during set ops and deletions; must keep map/index coherence and error-state behavior.
- **Study notes:** Follow `process_()` carefully; it is the central algorithm for efficient union/intersection/subtract/xor over sparse pages.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-bit-vector.hh`
- **Purpose:** Dense bounded bit-vector for known `[min,max]` ranges, optionally atomic element type.
- **Important symbols/config:** template `hb_bit_vector_t<atomic>`, constructor allocates contiguous bitmap, `add/del/range`, `hb_min_max_t`.
- **Dependencies:** `hb.hh`, `hb-atomic.hh`.
- **Integration role:** Useful where domain bounds are known and dense representation is cheaper than paged sparse sets.
- **Risks:** Out-of-range operations silently no-op via guards; atomic template changes `elt_t` semantics.
- **Study notes:** Compare tradeoffs versus `hb_bit_set_t`: this is bounded/dense and simpler, not sparse/unbounded.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-blob.cc`
- **Purpose:** Implements blob lifecycle, mutability transitions, file-backed creation (mmap/read fallback), and public C API behavior.
- **Important symbols/config:** `hb_blob_create(_or_fail)`, `create_sub_blob`, `get_data_writable`, `try_make_writable*`, mmap helpers, `_hb_blob_read_file`.
- **Dependencies:** `hb-blob.hh`, platform IO/mmap APIs, object/user-data framework, scope guard helpers.
- **Integration role:** Primary binary data abstraction for fonts/tables across HarfBuzz.
- **Risks:** Platform-specific mmap/writeability behavior; large-file limits (`length < 1<<31`), fallback reader memory growth limits, immutability constraints.
- **Study notes:** Trace memory mode transitions (`DUPLICATE`, `READONLY`, `READONLY_MAY_MAKE_WRITABLE`, `WRITABLE`) and ownership callbacks.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-blob.h`
- **Purpose:** Public C API declaration for blobs and memory mode enum.
- **Important symbols/config:** `hb_memory_mode_t`, creation/destruction/access APIs, user-data APIs, immutability APIs.
- **Dependencies:** `hb-common.h`.
- **Integration role:** Stable client-facing contract for supplying binary buffers/files.
- **Risks:** API misuse around memory mode semantics can cause aliasing/lifetime bugs.
- **Study notes:** The enum docs are operational guidance; read them as required usage constraints, not just comments.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-blob.hh`
- **Purpose:** Internal `hb_blob_t` struct definition and helper utilities, including blob recycling helpers.
- **Important symbols/config:** fields (`data`, `length`, `mode`, `destroy`), `destroy_user_data`, `replace_buffer`, `recycle_acquire/finalize/abort/stash`, `hb_blob_ptr_t`.
- **Dependencies:** `hb.hh`, `hb_blob` public API types.
- **Integration role:** Internal ownership mechanics backing the public blob API and encoder-side reuse optimization.
- **Risks:** Recycling path correctness depends on strict destroy-function identity (`recycle_data_destroy`) and careful replaced-buffer cleanup.
- **Study notes:** Recycling helpers are a performance pattern for repeated encode loops; examine callsites to see intended lifecycle.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-buffer-deserialize-json.hh`
- **Purpose:** Ragel-generated FSM for parsing JSON buffer serialization into glyph/unicode buffer contents.
- **Important symbols/config:** `_hb_buffer_deserialize_json`, transition tables, action handlers for `g/u/cl/dx/dy/ax/ay/fl`.
- **Dependencies:** `hb.hh`; expects `parse_int/parse_uint` and buffer/font APIs from includer (`hb-buffer-serialize.cc`).
- **Integration role:** Shared JSON deserializer used by both glyph and unicode buffer deserialization APIs.
- **Risks:** Generated-state-machine maintenance complexity; TODO unescaping of `\"` and `\\` in glyph name strings is incomplete.
- **Study notes:** Prefer studying `.rl` source semantics (referenced in `#line`) rather than raw transition arrays.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-buffer-deserialize-text-glyphs.hh`
- **Purpose:** Ragel-generated parser for text glyph serialization format (`[glyph=cluster@offset+advance#flags...]`).
- **Important symbols/config:** `_hb_buffer_deserialize_text_glyphs`, actions for glyph-name parse and numeric fields.
- **Dependencies:** `hb.hh`; relies on helper parse funcs and buffer/font methods.
- **Integration role:** Text-mode glyph input path for debugging/tools/roundtrip tests.
- **Risks:** TODO delimiter escaping not implemented; malformed inputs may partially consume and stop.
- **Study notes:** Use format emitted by serializer to understand accepted grammar and optional fields ordering.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-buffer-deserialize-text-unicode.hh`
- **Purpose:** Ragel-generated parser for text unicode serialization (`<U+XXXX=cluster|...>`).
- **Important symbols/config:** `_hb_buffer_deserialize_text_unicode`, `parse_hex` for codepoint, optional cluster parsing.
- **Dependencies:** `hb.hh`; parse helpers and buffer APIs.
- **Integration role:** Text-mode unicode input path before shaping.
- **Risks:** Grammar is strict; invalid token boundaries fail parsing. Partial parse behavior depends on `end_ptr`.
- **Study notes:** Compare with glyph-text parser: this one is narrower and uses fixed `U+` hex codepoint form.

## `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-buffer-serialize.cc`
- **Purpose:** Implements buffer serialization/deserialization in text/json for glyph and unicode content.
- **Important symbols/config:** format list/convert APIs, `_serialize_*` helpers, public `hb_buffer_serialize*` and `hb_buffer_deserialize*`, parse helpers, includes generated deserializers.
- **Dependencies:** `hb-buffer.hh`, font APIs, generated parser headers.
- **Integration role:** Debugging, test fixtures, interoperability tooling, and roundtrip inspection of buffer state.
- **Risks:** Fixed-size local staging buffers (`char b[1024]`) rely on bounded field sizes; escaping is partial in some text/json paths; behavior differs by content type and flags.
- **Study notes:** Follow flag interactions (`NO_POSITIONS`, `NO_ADVANCES`, `NO_GLYPH_NAMES`, extents/flags) and understand that serializers/deserializers are not fully symmetric for all edge escaping cases.

