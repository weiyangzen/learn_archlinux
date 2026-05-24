# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/ReverseChainSingleSubstFormat1.hh

Source group: `group-013989-0b13be94dbd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/AlternateSet.hh`
- **Purpose:** Represents one GSUB AlternateSet table: a list of alternate glyph IDs for a single covered input glyph.
- **Key symbols/config:** `AlternateSet<Types>`, `alternates` (`Array16Of<Types::HBGlyphID>`), `apply()` uses lookup-mask bit selection and optional random (`rand`) path.
- **Dependencies:** HarfBuzz iterator/range helpers, apply/closure/collect contexts, serialization/subsetting APIs.
- **Integration role:** Used by alternate substitution format tables to fetch/apply alternates, expose alternates for API queries, and preserve alternates in subset output.
- **Risks:** Lookup-mask indexing is brittle if multiple features share bits (commented in code); random path marks full buffer `unsafe_to_break`; invalid `alt_index` gracefully no-ops.
- **Study notes:** `alt_index` is 1-based externally; `collect_alternates()` packs `(gid + (index<<24))` keying strategy for alternate maps.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/AlternateSubst.hh`
- **Purpose:** Top-level dispatcher for Alternate Substitution lookup subtables.
- **Key symbols/config:** Union of `format1` and optional `format2` (`HB_NO_BEYOND_64K` guarded), `dispatch()` on `u.format.v`.
- **Dependencies:** `AlternateSubstFormat1.hh`, generic lookup dispatch contexts.
- **Integration role:** Acts as lookup-type implementation behind GSUB lookup type 3 (Alternate).
- **Risks:** Serializer is explicitly marked outdated (16-bit and non-iterator-centric); format selection is fixed to 1 in serialize path; subset format choice TODO.
- **Study notes:** Runtime dispatch supports format 2 only when beyond-64K is enabled, but serialization path currently does not choose it.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/AlternateSubstFormat1.hh`
- **Purpose:** Implements AlternateSubst format 1/2 template variant (depending on `Types`) with coverage + alternate-set array.
- **Key symbols/config:** `coverage`, `alternateSet`, `apply()`, `get_glyph_alternates()`, `collect_glyph_alternates()`, `subset()`.
- **Dependencies:** `AlternateSet.hh`, coverage table infra, subset serializer with `subset_offset_array`.
- **Integration role:** Core execution path for alternate substitution and alternate enumeration APIs.
- **Risks:** `get_glyph_alternates()` indexes `alternateSet` by coverage result without explicit bounds check here (relies on sanitized font invariants).
- **Study notes:** Closure/collect pipelines use iterator combinators (`hb_zip`, `hb_filter`, `hb_map`) heavily; subset rebuilds both offsets and remapped coverage list.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/ChainContextSubst.hh`
- **Purpose:** Thin alias wrapper for chaining contextual substitution.
- **Key symbols/config:** `struct ChainContextSubst : ChainContext {};`
- **Dependencies:** Legacy include `hb-ot-layout-gsubgpos.hh` (`TODO move to new layout`).
- **Integration role:** Provides GSUB-specific type name for lookup type 6 dispatch.
- **Risks:** Migration TODO indicates technical debt in file organization.
- **Study notes:** No logic here; behavior comes entirely from shared `ChainContext` implementation in common GSUB/GPOS code.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/Common.hh`
- **Purpose:** Shared GSUB-local include hub and forward declaration site.
- **Key symbols/config:** Declares template helper `SingleSubst_serialize(...)`.
- **Dependencies:** `hb-serialize.hh`, `hb-ot-layout-gsubgpos.hh`.
- **Integration role:** Central header imported by most GSUB subtable files to avoid duplicated core includes.
- **Risks:** Minimal; mostly compile-time coupling point.
- **Study notes:** `SingleSubst_serialize` is implemented later in `SingleSubst.hh` and used by both single-subst formats during subset re-emit.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/ContextSubst.hh`
- **Purpose:** Thin alias wrapper for contextual substitution.
- **Key symbols/config:** `struct ContextSubst : Context {};`
- **Dependencies:** Shared GSUB/GPOS context implementation header.
- **Integration role:** GSUB lookup type 5 adapter in union dispatch.
- **Risks:** Same migration TODO as chain-context wrapper.
- **Study notes:** Behavior is inherited; this file mainly stabilizes type wiring in GSUB lookup union.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/ExtensionSubst.hh`
- **Purpose:** GSUB extension lookup wrapper.
- **Key symbols/config:** `struct ExtensionSubst : Extension<ExtensionSubst>`, `typedef SubstLookupSubTable SubTable`, `is_reverse()` declaration.
- **Dependencies:** Shared `Extension<>` template from GSUB/GPOS core.
- **Integration role:** Handles lookup type 7 indirection to extended subtables and reverse-direction query.
- **Risks:** `is_reverse()` only declared here; correctness depends on out-of-line implementation.
- **Study notes:** Important for large fonts where extension subtables bypass 16-bit offset limits.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/GSUB.hh`
- **Purpose:** Defines top-level GSUB table object extending generic GSUB/GPOS base.
- **Key symbols/config:** `struct GSUB : GSUBGPOS`, `tableTag = HB_OT_TAG_GSUB`, `subset()`, `sanitize()`, `closure_lookups()`.
- **Dependencies:** `SubstLookup`, base `GSUBGPOS`, face/blob types.
- **Integration role:** Entry point used by shaping/subsetting to access lookups and validate GSUB table.
- **Risks:** Blocklist behavior (`is_blocklisted`) is external; impacts runtime fallback decisions.
- **Study notes:** Exposes accelerator typedef and wrapper `GSUB_accelerator_t` for lookup precomputation.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/Ligature.hh`
- **Purpose:** Represents a single ligature rule (output ligature glyph + component sequence from second component onward).
- **Key symbols/config:** `ligGlyph`, `component` (`HeadlessArray16Of`), `apply()` with single-component fast-path and full `match_input`/`ligate_input`.
- **Dependencies:** Apply context match helpers, buffer messaging, subset serializer.
- **Integration role:** Unit rule consumed by `LigatureSet`; contributes to closure, glyph collection, and shaping-time ligation.
- **Risks:** Complex buffer index/unsafe-region handling; `count > HB_MAX_CONTEXT_LENGTH` rejects overly long entries; malformed inputs can trigger concat-safety marking.
- **Study notes:** Handles degenerate zero-component case in `collect_second()` by setting “full” second-set to disable fast filtering assumptions.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/LigatureSet.hh`
- **Purpose:** Container of ligature rules for one covered first glyph.
- **Key symbols/config:** `ligature` array of offsets; `apply()` has slow loop and optimized “second component” fast path (`HB_NO_OT_RULESETS_FAST_PATH` gate).
- **Dependencies:** `Ligature.hh`, iterator pipelines, buffer skippy iterator internals.
- **Integration role:** Main per-first-glyph evaluator used by LigatureSubst format tables.
- **Risks:** Fast path can be bypassed for skippable glyph scenarios; careful `unsafe_to_concat` propagation required to avoid invalid text segmentation.
- **Study notes:** `collect_seconds()` builds digest data used by external lookup caches for quick second-glyph pruning.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/LigatureSubst.hh`
- **Purpose:** Dispatcher wrapper for ligature substitution lookup subtables.
- **Key symbols/config:** Union with `format1` and optional `format2`; `dispatch()` by format.
- **Dependencies:** `LigatureSubstFormat1.hh`, context dispatch framework.
- **Integration role:** GSUB lookup type 4 top-level subtable implementation.
- **Risks:** Serialization path flagged as 16-bit-only legacy and not fully modernized for 24-bit GIDs; subset format-choice TODO.
- **Study notes:** Runtime supports format2 when enabled, but serializer currently hardcodes format1 choice.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/LigatureSubstFormat1.hh`
- **Purpose:** Implements ligature substitution format 1/2 template variant.
- **Key symbols/config:** `coverage`, `ligatureSet`, external cache (`coverage` mapping cache + `seconds` digest), special subset coverage packing logic.
- **Dependencies:** `LigatureSet.hh`, lookup cache macros (`HB_NO_OT_LAYOUT_LOOKUP_CACHE`), serializer link/virtual-link APIs.
- **Integration role:** Core ligature matching/apply/subset path for GSUB lookup type 4.
- **Risks:** Subset has platform-specific ordering workaround (older Windows 7 bug); ordering/link logic is delicate and regression-prone.
- **Study notes:** `apply()` optionally uses coverage cache and second-component digest for speed; subset only keeps entries whose ligature outputs remain in glyphset.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/MultipleSubst.hh`
- **Purpose:** Dispatcher wrapper for multiple-substitution lookup subtables.
- **Key symbols/config:** Union with format1/format2 (`MediumTypes` conditional), iterator-based `serialize()`.
- **Dependencies:** `MultipleSubstFormat1.hh`, generic context dispatch.
- **Integration role:** GSUB lookup type 2 entry point.
- **Risks:** Subset format choice is TODO; serializer always emits format1.
- **Study notes:** Unlike alternate/ligature wrappers, this serializer is already iterator-driven and sorted-source constrained.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/MultipleSubstFormat1.hh`
- **Purpose:** Implements multiple substitution (one glyph -> sequence) format 1/2 template variant.
- **Key symbols/config:** `coverage`, `sequence`, `apply()`, `serialize()` over sorted map of input->sequence.
- **Dependencies:** `Sequence.hh`, subset filtering/mapping infra.
- **Integration role:** Execution and serialization core for lookup type 2.
- **Risks:** Correctness depends on coverage/sequence index consistency from sanitized font data.
- **Study notes:** Subset keeps only entries where covered input survives glyphset and target `Sequence` subtable also subsets successfully.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/ReverseChainSingleSubst.hh`
- **Purpose:** Dispatcher wrapper for reverse chaining single substitution.
- **Key symbols/config:** Union contains only `format1`; `dispatch()` on format field.
- **Dependencies:** `ReverseChainSingleSubstFormat1.hh`.
- **Integration role:** GSUB lookup type 8 top-level.
- **Risks:** Only one format supported; invalid format values fall back to default-return path.
- **Study notes:** Reverse-chain behavior details are all in format1 file.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/ReverseChainSingleSubstFormat1.hh`
- **Purpose:** Implements reverse chaining single substitution with backtrack/lookahead coverages and substitute array.
- **Key symbols/config:** `coverage`, `backtrack`, `lookaheadX` (layout trick via `StructAfter`), `substituteX`, `apply()` with `match_backtrack`/`match_lookahead`.
- **Dependencies:** Coverage matching helpers, outbuffer unsafe-break/concat APIs, subset serializer helpers.
- **Integration role:** Handles right-to-left contextual replacement semantics (no recursive chaining into this type).
- **Risks:** Non-trivial struct layout access (`StructAfter`) and manual sanitation sequence; apply forbids non-root nesting; index/substitute length mismatch guarded.
- **Study notes:** Subset serializes backtrack/lookahead coverage-offset arrays and remapped coverage/substitute pairs; requires both source and substitute glyphs in subset glyphset.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/Sequence.hh`
- **Purpose:** Represents one output sequence used by multiple substitution.
- **Key symbols/config:** `substitute` array, `apply()` with 1-glyph replace fast-path, 0-glyph deletion compatibility path, multi-glyph expansion path.
- **Dependencies:** Buffer component/ligature-prop helpers, output glyph APIs.
- **Integration role:** Consumed by MultipleSubst format table for actual output emission.
- **Risks:** Zero-length substitution is spec-disallowed but intentionally supported for Uniscribe compatibility; expansion must preserve ligature attachment semantics.
- **Study notes:** For non-zero multi output, component properties are assigned unless original glyph already carries a ligature id.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/SingleSubst.hh`
- **Purpose:** Dispatcher and serializer chooser for single substitution formats.
- **Key symbols/config:** Union supports formats 1/2 (+3/4 for beyond-64K), `serialize()` chooses delta format vs explicit mapping format.
- **Dependencies:** `SingleSubstFormat1.hh`, `SingleSubstFormat2.hh`, `HB_NO_BEYOND_64K`.
- **Integration role:** GSUB lookup type 1 top-level implementation.
- **Risks:** Format-selection logic depends on iterator sortedness and constant-delta detection; misordered input would break assumptions.
- **Study notes:** `SingleSubst_serialize` helper embeds this wrapper and is reused by subset code from both concrete formats.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/SingleSubstFormat1.hh`
- **Purpose:** Delta-based single substitution format (input glyph + constant delta mod mask).
- **Key symbols/config:** `deltaGlyphID`, mask computed from `Types::size` (16-bit vs 24-bit), closure safeguards against runaway expansion.
- **Dependencies:** Coverage table population/intersection APIs, serializer assign/check.
- **Integration role:** Efficient representation when substitutions share same delta.
- **Risks:** Fuzzer/degenerate-font concerns explicitly handled (`check_ops`, closure overlap guard); relies on modulo arithmetic over type width.
- **Study notes:** Subset path converts to generic pair iterator then reuses `SingleSubst_serialize`, allowing automatic re-choice of best output format.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/SingleSubstFormat2.hh`
- **Purpose:** Explicit-mapping single substitution format (coverage-indexed substitute array).
- **Key symbols/config:** `substitute` array, `apply()` bounds check, closure path has heuristic branch for sparse active glyph sets.
- **Dependencies:** Coverage utilities, iterator serialization, shared alternate-collection helpers.
- **Integration role:** Used when delta encoding is not possible/optimal.
- **Risks:** Coverage/substitute size mismatch handled at apply-time; closure performance sensitive to glyph-set population heuristic.
- **Study notes:** Subset remaps both source and target glyphs and then routes through `SingleSubst_serialize` to allow output format re-optimization.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/SubstLookup.hh`
- **Purpose:** GSUB-specific lookup wrapper over generic `Lookup`, with subtable dispatch and helper serializers per lookup type.
- **Key symbols/config:** `SubTable = SubstLookupSubTable`, `is_reverse()`, `may_have_non_1to1()`, `apply()`, `closure()/closure_lookups()`, multiple `serialize_*` helpers.
- **Dependencies:** Generic lookup base, recurse-function hooks, subtable union dispatch.
- **Integration role:** Central execution object per lookup entry in GSUB lookup list.
- **Risks:** Recursive closure can grow glyph sets; code intentionally avoids flushing each recursive step to prevent timeouts, trading determinism for bounded-stage retries.
- **Study notes:** `would_apply()` uses external accelerator quick filter (`may_have(first glyph)`) before full dispatch.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GSUB/SubstLookupSubTable.hh`
- **Purpose:** Union type for all GSUB lookup subtables plus lookup-type enum and dispatcher.
- **Key symbols/config:** `Type` enum (1..8), union members for single/multiple/alternate/ligature/context/chain/extension/reverse-chain-single.
- **Dependencies:** All concrete GSUB subtable headers; friend access from `Lookup` and `SubstLookup`.
- **Integration role:** Dispatch pivot used by `Lookup::dispatch<SubTable>` and GSUB lookup runtime.
- **Risks:** Type/tag mismatch between lookup header type and actual subtable content would route to wrong union arm; relies on sanitized font metadata.
- **Study notes:** `intersects()` is implemented generically by constructing `hb_intersects_context_t` and reusing the same dispatcher path.

