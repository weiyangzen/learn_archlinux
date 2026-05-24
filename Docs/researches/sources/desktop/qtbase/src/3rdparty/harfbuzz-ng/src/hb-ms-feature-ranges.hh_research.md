# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ms-feature-ranges.hh

Source group: `group-013966-ba7a6ac49731`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-iter.hh`
- **Purpose:** Core generic iterator/pipeline framework for HarfBuzz internals (CRTP iterators + functional adaptors).
- **Important symbols/config:** `hb_iter_t`, `hb_iter_with_fallback_t`, `hb_iter_fallback_mixin_t`, traits (`hb_is_iterator`, `hb_is_iterable`, `hb_is_source_of`), adaptors (`hb_map`, `hb_filter`, `hb_reduce`, `hb_zip`, `hb_concat`, `hb_take`, `hb_chop`), algorithms (`hb_copy`, `hb_fill`, `hb_all/any/none`).
- **Dependencies:** `hb.hh`, `hb-algs.hh`, `hb-meta.hh`; heavily uses SFINAE/function-object macros (`HB_FUNCOBJ`, `hb_requires`).
- **Integration role:** Foundational abstraction reused across containers (`hb_array_t`, `hb_map_t`, sets, OpenType structs) to compose dataflow with low allocation/cost.
- **Risks:** Subtle correctness/perf traps in fallback paths (`__len__`/`__end__` may scan), sortedness annotations are contractual not strict proofs, infinite iterators (`hb_iota`, `hb_repeat`) require bounded consumers.
- **Study notes:** Start from CRTP contract methods (`__item__`, `__more__`, `__next__`...), then trace pipeline operator `|` and map/filter factory types.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-kbts.cc`
- **Purpose:** Optional KBTS-based shaper backend (`#ifdef HAVE_KBTS`) bridging HarfBuzz buffers/plans to `kb_text_shape`.
- **Important symbols/config:** KBTS integration macros (`KBTS_MALLOC/FREE/...`), per-plan cache `hb_kbts_shape_plan_data_t` (`config` + atomic reusable `scratchpad`), `_hb_kbts_shape`.
- **Dependencies:** `hb-shaper-impl.hh`, `kb_text_shape.h`, HarfBuzz face/font/buffer APIs, OT tag conversion (`hb_ot_tags_from_script_and_language`).
- **Integration role:** Converts HB script/language/direction/features to KBTS inputs, runs `kbts_ShapeDirect`, writes glyph ids/clusters/positions back into `hb_buffer_t`.
- **Risks:** Vertical directions unsupported, per-glyph feature config allocation churn, careful atomic scratchpad exchange needed to avoid leaks/races, result cleanup relies on robust `goto done` path.
- **Study notes:** Follow lifecycle: face data create/destroy -> shape-plan config caching -> scratchpad acquire/release -> per-glyph config push -> shape -> buffer rewrite.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-kern.hh`
- **Purpose:** Generic kerning application machine parameterized by `Driver::get_kerning(g1,g2)`.
- **Important symbols/config:** `hb_kern_machine_t<Driver>`, `crossStream` mode, `kern_mask`, `scale` flag, `OT::hb_ot_apply_context_t` skip iterator with `IgnoreMarks`.
- **Dependencies:** `hb-open-type.hh`, `hb-aat-layout-common.hh`, `hb-ot-layout-gpos-table.hh`.
- **Integration role:** Applies pair kerning directly to `hb_buffer_t` advances/offsets, marks unsafe break ranges, and sets attachment scratch flags for cross-stream placement.
- **Risks:** Integer split (`kern>>1`) and direction-specific handling can create subtle asymmetry; incorrect `kern_mask`/lookup props can skip intended pairs.
- **Study notes:** Verify flow around `skippy_iter.next()` and `idx = skippy_iter.idx`; this controls pair traversal and break-safety propagation.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-limits.hh`
- **Purpose:** Central compile-time safety/resource limits for shaping, parsing, repacking, and raster/gpu paths.
- **Important symbols/config:** `HB_BUFFER_MAX_LEN_*`, `HB_BUFFER_MAX_OPS_*`, `HB_MAX_NESTING_LEVEL`, `HB_CLOSURE_MAX_STAGES`, graph/repacker/SVG/glyf/CFF bounds.
- **Dependencies:** `hb.hh` only.
- **Integration role:** Acts as global guardrails against pathological fonts/input sizes and runaway algorithms.
- **Risks:** Overly low overrides can break valid fonts; overly high values can increase DoS/memory risk.
- **Study notes:** Cross-check build-time overrides and where each limit is enforced in shaping/subsetting/raster code.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-machinery.hh`
- **Purpose:** Low-level memory-layout and lazy-loading infrastructure.
- **Important symbols/config:** `StructAtOffset*`, `StructAfter`, size assertion macros (`DEFINE_SIZE_*`), `hb_lazy_loader_t` + face/table specializations.
- **Dependencies:** `hb.hh`, `hb-blob.hh`, `hb-dispatch.hh`, `hb-sanitize.hh`.
- **Integration role:** Enables safe-ish binary-structure pointer math and thread-safe on-demand object/table materialization from faces/blobs.
- **Risks:** Pointer arithmetic misuse is high-impact; lazy loader destruction/exchange correctness is concurrency-sensitive.
- **Study notes:** Understand `hb_data_wrapper_t` + `WheresData` trick (data pointer located before loader) and null-object behavior (`Funcs::get_null()`).

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-map.cc`
- **Purpose:** C API implementation for `hb_map_t` (public opaque int->int map object).
- **Important symbols/config:** lifecycle (`hb_map_create/get_empty/reference/destroy`), CRUD, equality/hash/copy/update, iteration (`hb_map_next`), key/value extraction to sets.
- **Dependencies:** `hb-map.hh` (actual container implementation), object infra/user-data APIs.
- **Integration role:** Stable ABI layer delegating to C++ `hb_map_t` methods.
- **Risks:** `hb_map_next` invalid if map mutates during iteration; `hb_map_copy` returns empty singleton on allocation failure.
- **Study notes:** This file is thin wrappers; real behavior/perf lives in `hb-map.hh`.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-map.h`
- **Purpose:** Public C header for HarfBuzz map API.
- **Important symbols/config:** `HB_MAP_VALUE_INVALID`, opaque `hb_map_t`, full API signatures including user-data and iterator-like `hb_map_next`.
- **Dependencies:** `hb-common.h`, `hb-set.h`; guarded for include via `<hb.h>`.
- **Integration role:** ABI contract for clients; decouples internals from external consumers.
- **Risks:** API users may assume ordering from `hb_map_next` (explicitly undefined).
- **Study notes:** Compare with `hb-set.h` patterns; same object ownership conventions.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-map.hh`
- **Purpose:** Internal generic open-addressing hash map (`hb_hashmap_t`) and concrete `hb_map_t`.
- **Important symbols/config:** `item_t` with tombstone flags (`is_real_`, `is_used_`), `alloc`/rehash logic, quadratic probing (`i + ++step`), `prime_for` table, iterator projections (`keys()`, `values()`), sink operator `<<`.
- **Dependencies:** `hb.hh`, `hb-set.hh`, iterator framework (`hb_copy`, `hb_map`, `hb_filter`).
- **Integration role:** Core map engine used by public map and other internals needing hash tables.
- **Risks:** Tombstone/occupancy tuning impacts perf; `clear()` reconstructs items and must preserve Null-singleton immutability assumptions; hash truncates to 30 bits.
- **Study notes:** Read `set_with_hash` + `fetch_item` pair carefully; they define probing invariants and overwrite semantics.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-meta.hh`
- **Purpose:** Internal metaprogramming utility layer (traits, SFINAE, forwarding helpers).
- **Important symbols/config:** `hb_void_t`, `hb_enable_if/hb_requires`, `hb_priority`, `HB_AUTO_RETURN`, type traits (`hb_remove_*`, `hb_decay`), `hb_deref`, `hb_reference_wrapper`.
- **Dependencies:** `hb.hh`, C++ STL type traits/memory/utility.
- **Integration role:** Enables concise pre-C++20-style generic programming throughout HarfBuzz.
- **Risks:** Macro-heavy SFINAE can yield opaque compile errors; subtle overload resolution dependencies.
- **Study notes:** `hb_deref` and `hb_reference_wrapper` are central for iterator/projector behavior across pointers/smart pointers/references.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ms-feature-ranges.hh`
- **Purpose:** Build Microsoft-shaper-style contiguous feature ranges from HB feature intervals.
- **Important symbols/config:** `hb_ms_feature_t`, event model (`hb_ms_feature_event_t`), active-set sorting/override order, outputs `feature_records` + `range_records`.
- **Dependencies:** `hb.hh`, `hb_vector_t`, `hb_feature_t`.
- **Integration role:** Converts HB feature spans into compact per-range feature snapshots and cluster-based run counts (`hb_ms_make_feature_ranges`).
- **Risks:** Relies on event ordering and pointer fixups after vector growth; incorrect cluster assumptions can mis-segment ranges.
- **Study notes:** The “strategic final event” and reinterpret-cast offset staging are key implementation tricks.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-multimap.hh`
- **Purpose:** Simple int->(one or many ints) helper with optimized single-value fast path.
- **Important symbols/config:** `singulars` (`hb_map_t`) plus `multiples` (`hb_hashmap_t<..., hb_vector_t<...>>`), `add`, `get`, `in_error`.
- **Dependencies:** `hb-map.hh`, `hb-vector.hh`.
- **Integration role:** Avoids vector allocation until a key has >1 value.
- **Risks:** `alloc()` only preallocates `singulars`; heavy multi-valued workloads may still reallocate in `multiples`.
- **Study notes:** Good example of pragmatic split-structure optimization in HarfBuzz containers.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-mutex.hh`
- **Purpose:** Platform-abstracted mutex + RAII lock wrapper.
- **Important symbols/config:** backend selection via macros (`pthread`, Windows `CRITICAL_SECTION`, `std::mutex`, or no-op with `HB_NO_MT`), `hb_mutex_t`, `hb_lock_t`.
- **Dependencies:** `hb.hh`, and platform headers based on compile flags.
- **Integration role:** Synchronization primitive used by object/user-data and other mutable shared structures.
- **Risks:** In `HB_NO_MT` builds locking is disabled by design; safety depends on single-threaded use assumptions.
- **Study notes:** `alignas + char buffer` stores backend mutex without direct member type dependency.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-null.hh`
- **Purpose:** Null-object and “crap” fallback pools for safe-ish default references and bug containment.
- **Important symbols/config:** `Null(Type)`, `Crap(Type)`, pool size `HB_NULL_POOL_SIZE`, traits (`hb_null_size`, `hb_static_size`), `hb_nonnull_ptr_t`.
- **Dependencies:** `hb.hh`, `hb-meta.hh`.
- **Integration role:** Underpins pervasive “return Null/Crap instead of crashing” style in table accessors and containers.
- **Risks:** `Crap` pool is global and intentionally not thread-local; hides certain logic bugs while avoiding invalid memory access.
- **Study notes:** Understand the distinction: `Null` is const canonical data; `Crap` is writable scratch copy for non-const fallbacks.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-number-parser.hh`
- **Purpose:** Generated Ragel finite-state parser for decimal/exponent floating-point parsing (`strtod_rl`).
- **Important symbols/config:** FSM tables (`_double_parser_*`), `_pow10` for bounded exponent scaling, overflow handling to `DBL_MIN/DBL_MAX`.
- **Dependencies:** `hb.hh`; generated from `hb-number-parser.rl`.
- **Integration role:** Deterministic, locale-independent parsing used by HarfBuzz number utilities.
- **Risks:** Exponent/frac limits are deliberately capped; behavior differs from libc `strtod` for some edge cases.
- **Study notes:** Ignore transition tables initially; read action blocks and post-processing (`frac_count`, exponent sign/overflow).

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-number.cc`
- **Purpose:** Small parsing wrappers for int/uint/double with buffer-bound semantics.
- **Important symbols/config:** `_parse_number` copies up to 31 chars into local buffer for `strtol/strtoul`; `hb_parse_double` uses `strtod_rl`.
- **Dependencies:** `hb-number.hh`, `hb-number-parser.hh`, libc conversion funcs.
- **Integration role:** Shared utility for parsing textual numeric options/config fragments in HarfBuzz internals/tools.
- **Risks:** Integer parsing truncates long inputs to 31 chars before parse; whole-buffer checks prevent partial acceptance when requested.
- **Study notes:** `whole_buffer` semantics are key for caller correctness.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-number.hh`
- **Purpose:** Internal declarations for numeric parse helpers.
- **Important symbols/config:** `hb_parse_int`, `hb_parse_uint`, `hb_parse_double` with optional `whole_buffer` and base.
- **Dependencies:** none besides prior HarfBuzz include context.
- **Integration role:** Header contract consumed by internal parsing sites.
- **Risks:** Minimal; behavior details live in `.cc`.
- **Study notes:** Treat as API surface paired with `hb-number.cc`.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-object.hh`
- **Purpose:** Core object model: refcounting, mutability bit, thread-safe user-data attachment.
- **Important symbols/config:** `hb_object_header_t`, `hb_reference_count_t`, `hb_user_data_array_t`, helpers (`hb_object_create/reference/destroy/set_user_data`), `hb_lockable_set_t`.
- **Dependencies:** `hb-atomic.hh`, `hb-mutex.hh`, `hb-vector.hh`.
- **Integration role:** Shared lifecycle machinery for most HarfBuzz public objects (`face`, `font`, `map`, etc.).
- **Risks:** Concurrency correctness depends on atomic/mutex interplay; inert/null objects bypass normal ref/destroy paths.
- **Study notes:** Follow creation-to-destruction sequence and the lazy allocation of user-data array with `cmpexch` retry.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-open-file.hh`
- **Purpose:** OpenType container-level structures and serialization/sanitization (`sfnt`, `ttc`, `dfont` resource fork).
- **Important symbols/config:** `OpenTypeFontFile`, `OpenTypeOffsetTable`, `TableRecord`, `TTCHeader`, resource-fork structs (`ResourceMap`, `ResourceForkHeader`), tag enums (`OTTO`, `ttcf`, etc.).
- **Dependencies:** `hb-open-type.hh`, `hb-ot-head-table.hh`.
- **Integration role:** Entry point for reading/writing top-level font file organization and table directory checksums.
- **Risks:** Complex offset arithmetic across multiple container formats; malformed fonts stress sanitize paths.
- **Study notes:** Distinguish face-level (`OpenTypeFontFace`) from container-level (`OpenTypeFontFile`) responsibilities.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-open-type.hh`
- **Purpose:** Massive foundational binary-type framework for OT/CFF parsing, serialization, and sanitation.
- **Important symbols/config:** endian numeric wrappers (`NumType`, `HBUINT*`), offsets (`OffsetTo`, `NNOffset*`), arrays (`ArrayOf`, `SortedArrayOf`, `CFFIndex`), varints (`HBUINT32VAR`), tuple value codec.
- **Dependencies:** `hb.hh`, `hb-blob.hh`, `hb-face.hh`, `hb-machinery.hh`, `hb-meta.hh`, `hb-subset.hh`.
- **Integration role:** Defines almost all typed views over OpenType bytes and associated generic methods used across table implementations.
- **Risks:** Extremely high coupling and template complexity; small mistakes in offset/null handling can cascade into memory safety issues.
- **Study notes:** Learn in layers: primitive numeric types -> offsets -> array containers -> specialized constructs (CFFIndex/TupleValues).

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-cff-common.hh`
- **Purpose:** Shared CFF/CFF2 helpers and data structures (dict serialization, FDArray/FDSelect, subrs helpers).
- **Important symbols/config:** `StructAtOffsetOrNull`, `Dict` serializers (`serialize_int*_op`, `serialize_link*_op`), `FDSelect` formats 0/3, `Subrs`.
- **Dependencies:** `hb-open-type.hh`, `hb-bimap.hh`, `hb-ot-layout-common.hh`, CFF dict interpreter headers, subset plan headers.
- **Integration role:** Common substrate used by CFF table parsing/subsetting/serialization codepaths.
- **Risks:** FDSelect range validation and offset sanitation are critical for glyph->FD mapping correctness.
- **Study notes:** Focus on format-switch behavior in `FDSelect` and dictionary operand/opcode emission helpers.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-cff1-std-str.hh`
- **Purpose:** Data list of CFF1 standard string names via repeated `HB_STR(...)` macro invocations.
- **Important symbols/config:** No logic; compile-time inclusion pattern depends on caller-defining `HB_STR`.
- **Dependencies:** Macro contract from includer; guarded header pattern intentionally atypical.
- **Integration role:** Canonical standard SID string table source used to generate lookup structures.
- **Risks:** Include misuse (without `HB_STR` definition) yields build errors or wrong expansions.
- **Study notes:** Treat as data include, not standalone API.

### `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/hb-ot-cff1-table.cc`
- **Purpose:** CFF1 runtime logic: standard/expert encoding/charset lookups, glyph extents/path extraction via charstring interpreter, SEAC component handling.
- **Important symbols/config:** static mapping tables, lookup methods on `OT::cff1`, bounds/path helper structs, opsets (`cff1_cs_opset_extents_t`, `cff1_cs_opset_path_t`, `cff1_cs_opset_seac_t`), accelerator methods `get_extents`, `get_path`, `get_seac_components`.
- **Dependencies:** `hb-ot-cff1-table.hh`, `hb-cff1-interp-cs.hh`, draw/session APIs, enabled only when `!HB_NO_CFF`.
- **Integration role:** Bridges parsed CFF charstrings to HarfBuzz geometry/drawing interfaces and encoding conversions.
- **Risks:** Large static tables must stay consistent; SEAC recursion/validation guarded by `in_seac` flags; invalid glyph/FD indices must fail safely.
- **Study notes:** Trace `_get_bounds` and `_get_path` flows through interpreter env/opsets; that is the executable heart of CFF1 outline handling.

