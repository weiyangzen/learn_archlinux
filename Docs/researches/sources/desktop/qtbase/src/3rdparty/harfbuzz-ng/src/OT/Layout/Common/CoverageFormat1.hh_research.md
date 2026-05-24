# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/Common/CoverageFormat1.hh

Source group: `group-013986-69b78726c8c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Coverage.hh`
**Purpose**
- Defines `OT::Layout::Common::Coverage`, the format-dispatch wrapper for OpenType Coverage tables.
- Unifies lookup, iteration, serialization, subsetting, intersection, and cost logic across coverage encodings.

**Important symbols / configuration**
- Union `u` with `format` tag and concrete payloads:
  - `CoverageFormat1_3<SmallTypes>` / `CoverageFormat2_4<SmallTypes>`
  - Optional `CoverageFormat1_3<MediumTypes>` / `CoverageFormat2_4<MediumTypes>` behind `#ifndef HB_NO_BEYOND_64K`
- `sanitize()` dispatches by `u.format.v`.
- `get_coverage()` and cache-aware overloads:
  - `hb_ot_layout_mapping_cache_t`
  - `hb_ot_layout_binary_cache_t`
- `serialize()` chooses format by density heuristic (`count <= num_ranges * 3` => format 1 if sorted), and checks glyph ID max (`0xFFFF` or `0xFFFFFF` depending on config).
- `subset()` remaps glyphs via subset plan and reserializes.
- Nested `iter_t` provides sorted iteration over covered glyph IDs.

**Dependencies**
- Internal HarfBuzz infra: `types.hh`, serialize/sanitize contexts, iterator pipeline adapters, cache types, subset plan/map APIs.
- Concrete format implementations in `CoverageFormat1.hh` and `CoverageFormat2.hh`.

**Integration role**
- Core adapter used by GSUB/GPOS/OpenType layout logic wherever Coverage tables are read/written.
- Centralizes policy decisions (format selection, cache encoding for “not covered”, beyond-64K support).

**Risks**
- Relies on format tag correctness; unknown format defaults to benign fallbacks (`NOT_COVERED`, `false`), which is safe but may hide malformed data effects.
- Serialization behavior depends on sortedness detection; unsorted input forces/risk-shifts to format 2 path.
- `subset()` constructs a cached sorted vector to avoid multi-pass iterator invalidation; failures there return `bool(glyphs)`.

**Study notes**
- Read this as the dispatch/control plane; details of actual table algorithms live in format headers.
- `hb_barrier()` and conservative fallbacks show hardening against malformed/fuzzed font data.

---

## `CoverageFormat1.hh`
**Purpose**
- Implements Coverage format 1/3 style: explicit sorted glyph array, one coverage index per glyph position.

**Important symbols / configuration**
- `NOT_COVERED = (unsigned)-1` sentinel.
- `CoverageFormat1_3<Types>` fields:
  - `coverageFormat`
  - `SortedArray16Of<Types::HBGlyphID> glyphArray`
- Key methods:
  - `get_coverage()` via binary find in sorted array.
  - `serialize()` writes sorted glyph list.
  - `intersects()` uses heuristic to iterate either set or array based on estimated cost.
  - `collect_coverage()` uses `add_sorted_array`.
  - `iter_t` linear iterator over `glyphArray`.

**Dependencies**
- HarfBuzz sorted array container and search helpers.
- `hb_set_t` for intersection and membership checks.

**Integration role**
- Efficient for sparse/non-contiguous coverage sets where explicit glyph listing is compact enough.
- Used through `Coverage` dispatcher; never selected directly by callers in normal flow.

**Risks**
- Assumes sorted storage semantics; corruption is primarily guarded by array sanitize and bfind behavior.
- `intersects_coverage(index)` trusts caller index validity into `glyphArray[index]`.

**Study notes**
- Complexity profile is binary-search lookup + compact storage when ranges are not beneficial.
- Good contrast point against format 2’s range-based encoding.

---

## `CoverageFormat2.hh`
**Purpose**
- Implements Coverage format 2/4 style: sorted range records (`first..last`) with starting coverage value.

**Important symbols / configuration**
- `CoverageFormat2_4<Types>` fields:
  - `coverageFormat`
  - `SortedArray16Of<RangeRecord<Types>> rangeRecord`
- Key methods:
  - `get_coverage()` via range bsearch and offset arithmetic.
  - `get_population()` sums populations across ranges, saturates to `UINT_MAX`.
  - `serialize()` builds contiguous ranges from input, tracks unsorted input and qsorts records if needed.
  - `intersects_coverage(index)` finds containing range by coverage index lookup.
  - `intersect_set()` contains explicit broken-table guard to avoid pathological loops.
  - `iter_t` enforces monotonic/consecutive coverage values; aborts iteration on broken tables.

**Dependencies**
- `RangeRecord.hh` (`RangeRecord<Types>` and comparator).
- HarfBuzz array/search/sort utilities, set and iterator pipelines.

**Integration role**
- Preferred when coverage has many contiguous runs; reduces table size and can speed certain scans.
- Main robustness layer for malformed range tables during iteration/intersection.

**Risks**
- If inputs are unsorted/overlapping, serialize path sorts by range comparator but resulting semantics depend on upstream data quality.
- Runtime guards intentionally stop iteration on invalid continuity to prevent DoS/fuzzer timeout patterns.

**Study notes**
- This file carries most of the malformed-table defensive logic (especially iterator and intersection guards).
- Coverage index continuity is treated as an invariant for downstream callers.

---

## `RangeRecord.hh`
**Purpose**
- Defines `RangeRecord<Types>`, the primitive record for range-based coverage/class-like structures.

**Important symbols / configuration**
- Fields: `first`, `last`, `value`.
- Methods:
  - `cmp(g)` for interval comparison.
  - static `cmp_range()` for sorting by `first`, then `last`, then `value`.
  - `get_population()` with invalid-range guard (`last < first` => 0).
  - `intersects(hb_set_t)` and `collect_coverage(set_t)` helpers.
- Null-object support:
  - Declares external `_hb_Null_OT_RangeRecord[9]`.
  - Specializes `Null<RangeRecord<Spec>>` using reinterpret cast.
  - Comment notes namespace/macro limitation workaround.

**Dependencies**
- HarfBuzz scalar/types abstractions (`Types::HBGlyphID`, `HBUINT16`), sanitize context, set APIs, `Null<>` framework.

**Integration role**
- Shared low-level building block for `CoverageFormat2_4` and likely other range-based OpenType structures.
- Supplies ordering/comparison primitives needed for bsearch/qsort and serialization normalization.

**Risks**
- `collect_coverage()` and `intersects()` assume caller handles malformed/overlapping table policies; record itself is minimal.
- Null-object byte-size coupling (`[9]`) is architecture/packing sensitive but intentionally fixed by HarfBuzz conventions.

**Study notes**
- Very small but foundational: correctness of range compare/order directly affects format 2 lookup behavior and table safety.

