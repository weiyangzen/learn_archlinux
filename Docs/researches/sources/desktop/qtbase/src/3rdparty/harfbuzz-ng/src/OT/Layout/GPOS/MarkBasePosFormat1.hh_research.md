# Research: sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/MarkBasePosFormat1.hh

Source group: `group-013988-ef2c2fcd7f4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/Anchor.hh`
- **Purpose:** Tagged union wrapper for GPOS `Anchor` formats 1/2/3; central dispatch for sanitize/apply/subset/variation-index collection.
- **Important symbols/config:** `u.format.v` selector; `sanitize()`, `get_anchor()`, `subset()`, `collect_variation_indices()`.
- **Dependencies:** `AnchorFormat1/2/3`, HarfBuzz sanitize/apply/subset contexts.
- **Integration role:** Used by mark/cursive/pair structures via `Offset16To<Anchor>`; normalizes behavior across anchor encodings.
- **Risks/study notes:** Unknown `format` sanitizes as true but is ignored at runtime (safe fallback but permissive); subset has behavior change for format 2 under `HB_SUBSET_FLAGS_NO_HINTING` (downgrade to format 1).

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/AnchorFormat1.hh`
- **Purpose:** Simple fixed anchor (`xCoordinate`,`yCoordinate`) in design units.
- **Important symbols/config:** `format==1`, `get_anchor()` scales via `font->em_fscale_*`, `copy()` forces `out->format=1`.
- **Dependencies:** `hb_font_t`, serializer/sanitizer contexts.
- **Integration role:** Baseline anchor form; also target downgrade format for subsetting from richer anchor forms.
- **Risks/study notes:** No glyph-dependent logic; accuracy depends entirely on font scaling path.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/AnchorFormat2.hh`
- **Purpose:** Anchor with optional contour-point-based hinted positioning.
- **Important symbols/config:** `anchorPoint`; `#ifdef HB_NO_HINTING` fallback to plain coordinates.
- **Dependencies:** `font->get_glyph_contour_point_for_origin`, ppem values.
- **Integration role:** Enables point-aligned cursive/mark attachment when hinting data is usable.
- **Risks/study notes:** If contour point fetch fails or ppem unavailable, silently falls back to scaled coordinates; subsetting may intentionally convert to format 1 when hinting removed.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/AnchorFormat3.hh`
- **Purpose:** Anchor with X/Y Device/Variation adjustment tables.
- **Important symbols/config:** `xDeviceTable`,`yDeviceTable`; `subset()` remaps variation indices and may adjust base coordinates by delta.
- **Dependencies:** `Device`, variation store/cache, subset plan `layout_variation_idx_delta_map`.
- **Integration role:** Main bridge between anchor placement and variable-font/device corrections.
- **Risks/study notes:** Complex subset flow (index remap + coordinate delta + possible format downgrade to 1); incorrect map entries can cause subset failure.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/AnchorMatrix.hh`
- **Purpose:** 2D matrix of anchor offsets (`rows x cols`) used by base/ligature/mark attachment tables.
- **Important symbols/config:** `rows`, `matrixZ`, `get_anchor()`, `subset()` over selected linearized indices.
- **Dependencies:** `Offset16To<Anchor, AnchorMatrix>`, sanitizer lazy mode.
- **Integration role:** Shared storage shape for classed anchors across multiple GPOS lookup types.
- **Risks/study notes:** Requires correct `cols` supplied by caller; lazy sanitize skips deep offset validation until use.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/ChainContextPos.hh`
- **Purpose:** Thin type alias wrapper for contextual chained positioning lookup subtype.
- **Important symbols/config:** `struct ChainContextPos : ChainContext {}`.
- **Dependencies:** `ChainContext` base implementation elsewhere.
- **Integration role:** Gives GPOS-specific type identity for dispatch tables.
- **Risks/study notes:** No local logic; behavior entirely inherited.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/Common.hh`
- **Purpose:** Shared GPOS attachment metadata and forward declarations.
- **Important symbols/config:** `attach_type_t` flags (`MARK`,`CURSIVE`), macros mapping attachment fields to `glyph_pos.var`, `SinglePos_serialize` template declaration.
- **Dependencies:** Glyph-position var slot layout conventions in HarfBuzz.
- **Integration role:** Common contract used by mark/cursive apply and final offset propagation.
- **Risks/study notes:** Macro field mapping is brittle if position var layout changes.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/ContextPos.hh`
- **Purpose:** Thin type wrapper for contextual positioning lookup subtype.
- **Important symbols/config:** `struct ContextPos : Context {}`.
- **Dependencies:** `Context` base.
- **Integration role:** Dispatch-time type marker in GPOS lookup union.
- **Risks/study notes:** No independent logic.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/CursivePos.hh`
- **Purpose:** Top-level dispatcher for cursive positioning subtable formats.
- **Important symbols/config:** union with `format` and `CursivePosFormat1`; `dispatch()` guarded by `may_dispatch`.
- **Dependencies:** `CursivePosFormat1`.
- **Integration role:** Lookup subtype entrypoint from generic `PosLookupSubTable`.
- **Risks/study notes:** Only format 1 supported; others default-return.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/CursivePosFormat1.hh`
- **Purpose:** Implements cursive attachment (entry/exit anchors), including chain reversal and subset/variation handling.
- **Important symbols/config:** `EntryExitRecord`, `reverse_cursive_minor_offset()`, `apply()` attachment graph updates, `ATTACH_TYPE_CURSIVE`.
- **Dependencies:** `Anchor`, coverage tables, apply iterator (`iter_input`), buffer unsafe-region APIs.
- **Integration role:** Core shaping logic for Arabic-style joining/connecting scripts in GPOS type 3.
- **Risks/study notes:** Complex chain rewiring and overflow guards (`int16_t attach_chain`) are correctness-critical; direction/lookup-props (`RightToLeft`) alter parent-child semantics.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/ExtensionPos.hh`
- **Purpose:** Wrapper for extension lookup indirection in GPOS.
- **Important symbols/config:** `struct ExtensionPos : Extension<ExtensionPos>`, `typedef PosLookupSubTable SubTable`.
- **Dependencies:** generic `Extension<>`.
- **Integration role:** Supports large/indirect subtables (lookup type 9).
- **Risks/study notes:** Logic delegated to shared extension framework.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/GPOS.hh`
- **Purpose:** Main GPOS table type and positioning lifecycle hooks.
- **Important symbols/config:** `GPOS : GSUBGPOS`, `position_start/finish_advances/finish_offsets`, `propagate_attachment_offsets()`, `collect_variation_indices()`.
- **Dependencies:** `PosLookup`, GSUB/GPOS common infra, buffer attachment scratch flags.
- **Integration role:** Global orchestration: runs lookup application and post-pass offset propagation/slant correction.
- **Risks/study notes:** Attachment propagation recursion bounded by `HB_MAX_NESTING_LEVEL`; incorrect chains could drop attachments. Post-slant modifies horizontal output offsets only.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/LigatureArray.hh`
- **Purpose:** Stores per-ligature `LigatureAttach` matrices and subsets them.
- **Important symbols/config:** `typedef AnchorMatrix LigatureAttach`; `subset()` filters by glyph/class usage and remaps coverage.
- **Dependencies:** glyph map/set, class mapping (`klass_mapping`), serializer.
- **Integration role:** Backing data for mark-to-ligature lookup.
- **Risks/study notes:** Non-empty check is class-mapping dependent; wrong class remap can accidentally drop valid attachments.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/MarkArray.hh`
- **Purpose:** Array of `MarkRecord`s with runtime mark attachment and subset support.
- **Important symbols/config:** `apply()` computes `attach_chain/type` and offsets from mark/base anchors; `Markclass_closure_and_remap_indexes()` helper.
- **Dependencies:** `MarkRecord`, `AnchorMatrix`, buffer attachment fields.
- **Integration role:** Reused by MarkBase/MarkLig/MarkMark to attach current mark to selected base/lig/mark2.
- **Risks/study notes:** `attach_chain` overflow guarded; if anchor missing for class/base combo, returns false to allow later subtables.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/MarkBasePos.hh`
- **Purpose:** Format dispatcher for mark-to-base positioning lookup.
- **Important symbols/config:** union of `MarkBasePosFormat1_2<SmallTypes>` and optional `<MediumTypes>` under `HB_NO_BEYOND_64K`.
- **Dependencies:** `MarkBasePosFormat1.hh`.
- **Integration role:** Lookup type 4 entrypoint for apply/sanitize/subset/collect contexts.
- **Risks/study notes:** Medium format compiled out in constrained builds.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/MarkBasePosFormat1.hh`
- **Purpose:** Full mark-to-base implementation (coverage, class mapping, anchor matrices, apply/subset/variation collection).
- **Important symbols/config:** `classCount`, `markArray`, `baseArray`, `accept()` filter for multiple-subst edge cases, caching via `last_base`.
- **Dependencies:** `MarkArray`, `AnchorMatrix`, lookup iterators/props.
- **Integration role:** Attaches combining marks to prior base glyph with class-specific anchor resolution.
- **Risks/study notes:** Backward base search and `accept()` logic are subtle and issue-driven; subset path can drop table when class population becomes zero.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/MarkLigPos.hh`
- **Purpose:** Format dispatcher for mark-to-ligature positioning lookup.
- **Important symbols/config:** same small/medium pattern as other mark lookups.
- **Dependencies:** `MarkLigPosFormat1.hh`.
- **Integration role:** Lookup type 5 dispatch node.
- **Risks/study notes:** No local logic.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/MarkLigPosFormat1.hh`
- **Purpose:** Mark-to-ligature attachment logic with component selection plus subset/variation collection.
- **Important symbols/config:** `ligatureArray`, `comp_count`, ligature ID/component matching rules for `comp_index`.
- **Dependencies:** `LigatureArray`, `MarkArray`, glyph info ligature metadata (`lig_id`,`lig_comp`).
- **Integration role:** Handles diacritic placement on ligatures, including component-aware behavior.
- **Risks/study notes:** Component index fallback to last component when IDs mismatch; subtle behavior around synthesized ligature metadata.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/MarkMarkPos.hh`
- **Purpose:** Format dispatcher for mark-to-mark positioning lookup.
- **Important symbols/config:** small/medium union + `dispatch()`.
- **Dependencies:** `MarkMarkPosFormat1.hh`.
- **Integration role:** Lookup type 6 entrypoint.
- **Risks/study notes:** No local algorithmic logic.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/MarkMarkPosFormat1.hh`
- **Purpose:** Implements attaching one combining mark to a prior combining mark.
- **Important symbols/config:** `mark1Coverage/mark2Coverage`, `classCount`, `mark1Array` + `mark2Array`, ligature-id/component compatibility checks in `apply()`.
- **Dependencies:** `MarkArray`, `AnchorMatrix` alias `Mark2Array`, lookup iterator.
- **Integration role:** Critical for stacked marks and complex combining sequences.
- **Risks/study notes:** Header self-include line is unusual (`#include "MarkMarkPosFormat1.hh"`), harmless due to include guard but likely accidental/no-op; attachment eligibility logic is delicate and failure returns concat-unsafe hints.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/MarkRecord.hh`
- **Purpose:** Per-mark class + anchor pointer record.
- **Important symbols/config:** `klass`, `markAnchor`, `subset()` remaps class via `klass_mapping`.
- **Dependencies:** `Anchor`, serializer, variation collector.
- **Integration role:** Fundamental row element for all mark attachment lookup types.
- **Risks/study notes:** Assumes class map contains source class during subset.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/PairPos.hh`
- **Purpose:** Dispatcher for pair positioning formats (format1 pair-set and format2 class-based; plus medium variants).
- **Important symbols/config:** format switch 1/2(/3/4).
- **Dependencies:** `PairPosFormat1.hh`, `PairPosFormat2.hh`.
- **Integration role:** Lookup type 2 root.
- **Risks/study notes:** Format-to-struct mapping must match serialized table format exactly.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/PairPosFormat1.hh`
- **Purpose:** Pair positioning format 1 (coverage + per-first-glyph `PairSet`).
- **Important symbols/config:** `valueFormat[2]`, `pairSet`, `compute_effective_value_formats()` for subsetting/instancing/hint stripping.
- **Dependencies:** `PairSet`, `ValueFormat`, optional lookup cache.
- **Integration role:** Handles sparse per-glyph kerning/value adjustments.
- **Risks/study notes:** Subset logic is snapshot/revert-heavy; correctness depends on value-format reduction and varstore delta mapping.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/PairPosFormat2.hh`
- **Purpose:** Pair positioning format 2 (class-based matrix).
- **Important symbols/config:** `classDef1/2`, `class1Count/class2Count`, flattened `values` matrix, optional `HB_SPLIT_KERN` path (currently disabled).
- **Dependencies:** `ValueFormat`, `ClassDef`, coverage, optional cache for coverage/class lookups.
- **Integration role:** Efficient dense kerning/value adjustments by class.
- **Risks/study notes:** Out-of-range class indexes guarded; large matrix plus device/variation handling makes subset/collect logic easy to regress.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/PairSet.hh`
- **Purpose:** Variable-stride array of `PairValueRecord`s for one first-glyph entry.
- **Important symbols/config:** `len`, `firstPairValueRecord`, `hb_bsearch` in `apply()`, `subset()` with serializer snapshot rollback.
- **Dependencies:** `PairValueRecord`, `ValueFormat`.
- **Integration role:** Runtime lookup for second glyph and value application in format-1 pair pos.
- **Risks/study notes:** Requires records sorted by `secondGlyph` for binary search correctness.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/PairValueRecord.hh`
- **Purpose:** One pair adjustment record: second glyph + concatenated value records.
- **Important symbols/config:** `context_t` for subset remap/copy, `collect_variation_indices()`, `get_values_1/2()`.
- **Dependencies:** `ValueFormat`, glyph map, variation delta map.
- **Integration role:** Element type consumed by `PairSet` and format-1 pair lookup processing.
- **Risks/study notes:** Value slicing depends on accurate `len1` from format; mismatch corrupts interpretation.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/PosLookup.hh`
- **Purpose:** GPOS lookup wrapper over generic `Lookup`.
- **Important symbols/config:** `SubTable=PosLookupSubTable`, `apply()`, `intersects()`, closure visitation/inactive marking, `subset()/sanitize()`.
- **Dependencies:** generic layout lookup infrastructure.
- **Integration role:** Per-lookup execution and analysis node inside `GPOS`.
- **Risks/study notes:** `is_reverse()` always false; reverse-application semantics are not used for GPOS.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/PosLookupSubTable.hh`
- **Purpose:** Union + type switch for all GPOS subtable kinds.
- **Important symbols/config:** `enum Type` 1..9 and `dispatch(context, lookup_type, ...)`.
- **Dependencies:** includes all subtype headers (`Single`, `Pair`, `Cursive`, `Mark*`, `Context`, `ChainContext`, `Extension`).
- **Integration role:** Core polymorphic dispatch hub from lookup type to concrete logic.
- **Risks/study notes:** Unknown type returns context default; relies on external caller passing valid lookup type.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/SinglePos.hh`
- **Purpose:** Dispatcher/serializer for single-glyph positioning formats 1/2.
- **Important symbols/config:** `get_format()` chooses format 1 if all value records equal, else format 2; `serialize()` forwards to chosen format.
- **Dependencies:** `SinglePosFormat1.hh`, `SinglePosFormat2.hh`, shared `SinglePos_serialize`.
- **Integration role:** Space-optimized emission during subsetting and runtime dispatch during apply/sanitize.
- **Risks/study notes:** Format auto-selection assumes iterator values are comparable and stable.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/SinglePosFormat1.hh`
- **Purpose:** Single positioning format 1 (one value record shared by all covered glyphs).
- **Important symbols/config:** sanitizer extra `check_ops` based on coverage population; `apply()`, `position_single()`, `subset()` with possible value-format reduction.
- **Dependencies:** `Coverage`, `ValueFormat`, `Common.hh`.
- **Integration role:** Compact form for uniform per-glyph shift/advance changes.
- **Risks/study notes:** Coverage can encode large ranges cheaply; manual op-budget adjustment is a defensive anti-DoS measure.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/SinglePosFormat2.hh`
- **Purpose:** Single positioning format 2 (per-covered-glyph value records).
- **Important symbols/config:** `valueCount`, indexed `values`, `compute_effective_format()` helper for subset.
- **Dependencies:** `Coverage`, `ValueFormat`, `SinglePos_serialize`.
- **Integration role:** Handles non-uniform per-glyph positioning data.
- **Risks/study notes:** Runtime guard for `index>=valueCount` protects malformed tables; subset pipeline can collapse output back to format 1 via `SinglePos` serializer.

## FILE: `sources/desktop/qtbase/src/3rdparty/harfbuzz-ng/src/OT/Layout/GPOS/ValueFormat.hh`
- **Purpose:** Bitfield schema and logic for interpreting/applying/copying/sanitizing GPOS `ValueRecord`s (placements, advances, device/variation offsets).
- **Important symbols/config:** flags (`xPlacement`..`yAdvDevice`), `get_len()`, `apply_value()`, `get_effective_format()`, `copy_values()`, device-table helpers.
- **Dependencies:** `Device`, variation store/index remap map, serializer/sanitizer contexts, font scaling.
- **Integration role:** Shared low-level engine used by Single/Pair and other value-bearing subtables.
- **Risks/study notes:** Correct pointer walking through optional fields is critical; device/variation copy path mutates base scalar values via mapped deltas, so map integrity directly affects subset correctness.

