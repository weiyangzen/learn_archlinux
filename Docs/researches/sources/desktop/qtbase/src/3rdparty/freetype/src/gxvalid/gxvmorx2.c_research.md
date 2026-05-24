# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmorx2.c

Source group: `group-013927-6738373f4d0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmorx0.c`
- Purpose: Validates `morx` subtable type 0 (Indic Script Rearrangement) state-table entries.
- Important symbols/configuration: `gxv_morx_subtable_type0_validate`, `gxv_morx_subtable_type0_entry_validate`, `GXV_GLYPHOFFSET_NONE`, reserved mask `0x1FF0`.
- Dependencies: `gxvmorx.h`, shared state-table validator `gxv_XStateTable_validate`, GXV macros (`GXV_LIMIT_CHECK`, `FT_INVALID_DATA`, tracing).
- Integration role: Hooks type-0 specific callbacks into `gxvalid->xstatetable` and delegates structural checks to shared machinery.
- Risks: Only checks reserved bits; semantic bits (`markFirst`, `markLast`, `dontAdvance`, verb) are mostly ignored unless debug macros enabled.
- Study notes: This file is a minimal policy layer over the common validator, good entry point for understanding callback wiring.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmorx1.c`
- Purpose: Validates `morx` type 1 (Contextual Substitution), including extra substitution lookup table(s).
- Important symbols/configuration: `GXV_morx_subtable_type1_StateOptRec`, `substitutionTable`, `substitutionTable_num_lookupTables`, header size macro, entry parser splitting `glyphOffset_p->ul` into `markIndex/currentIndex`.
- Dependencies: `gxvmorx.h`, `gxv_XStateTable_validate`, `gxv_set_length_by_ulong_offset`, `gxv_LookupTable_validate`, face glyph count (`gxvalid->face->num_glyphs`).
- Integration role: Extends base StateTable with one extra offset field and then validates lookup tables referenced by entry indices.
- Risks: `LookupFmt4_transit` has explicit `/* XXX: check range? */`; substitution table overlap checking is TODO; reserved bits only paranoia-fail (`GXV_SET_ERR_IF_PARANOID`), so behavior depends on validation strictness.
- Study notes: The index accumulation from entries to `substitutionTable_num_lookupTables` is key to understanding dynamic bounds for later table iteration.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmorx2.c`
- Purpose: Validates `morx` type 2 (Ligature Substitution) with three extra substructures: ligAction/component/ligature tables.
- Important symbols/configuration: `GXV_morx_subtable_type2_StateOptRec`, `gxv_morx_subtable_type2_opttable_load`, `gxv_morx_subtable_type2_ligActionIndex_validate`, `GXV_MORX_LIGACTION_ENTRY_SIZE`, 30-bit signed-ish ligAction offset interpretation.
- Dependencies: `gxvmorx.h`, shared XStateTable validator, offset-length splitter, face glyph count.
- Integration role: Supplies type-2 callbacks for entry decoding and validates selected ligAction rows plus ligature table payload.
- Risks: `lat_limit` is computed as `lat_base + optdata->ligActionTable` (likely suspicious; appears to ignore `ligActionTable_length`); ligature-table glyph check seems inverted (`if (lig_gid < num_glyphs) FT_INVALID_GLYPH_ID`) and may be a logic bug or typo; several checks are trace/paranoid-only.
- Study notes: This file has the densest offset arithmetic in the group; good candidate for targeted fuzzing and boundary-condition review.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmorx4.c`
- Purpose: Validates `morx` type 4 (Non-Contextual Glyph Substitution) by reusing `mort` type 4 logic.
- Important symbols/configuration: `gxv_morx_subtable_type4_validate` is a thin wrapper around `gxv_mort_subtable_type4_validate`.
- Dependencies: `gxvmorx.h`, `gxvmort` validator implementation.
- Integration role: Bridges `morx` dispatcher to existing `mort` type-4 validation path.
- Risks: Any `morx`/`mort` semantic drift will not be caught here since there is no type-4 morx-specific logic in this file.
- Study notes: Confirms intentional code reuse between `mort` and `morx` for this subtype.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmorx5.c`
- Purpose: Validates `morx` type 5 (Contextual Glyph Insertion), including insertion glyph list offset absent in `mort` type 5.
- Important symbols/configuration: `GXV_morx_subtable_type5_StateOptRec`, `insertionGlyphList`, `gxv_morx_subtable_type5_entry_validate` bitfield decoding, counts from flags and list indices from `glyphOffset_p->ul`.
- Dependencies: `gxvmorx.h`, shared XStateTable validator, offset-length splitter, limit checks.
- Integration role: Adds one extra post-entry-table structure (insertion list) to the standard StateTable flow and validates referenced slices.
- Risks: `InsertList_validate` mostly bounds-checks; in non-trace build it does not validate glyph IDs in insertion lists, so malformed but in-range data may pass.
- Study notes: Useful contrast with type 1: similar callback architecture, different payload interpretation.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvopbd.c`
- Purpose: Validates AAT `opbd` table (optical bounds), including lookup-based per-glyph value records.
- Important symbols/configuration: `GXV_opbd_DataRec` (`format`, `valueOffset_min`), `gxv_opbd_LookupValue_validate`, `gxv_opbd_LookupFmt4_transit`, supported version `0x00010000`, formats `0/1`.
- Dependencies: `gxvalid.h`, `gxvcommn.h`, lookup-table validator, control-point validator (`gxv_ctlPoint_validate`), root table bounds.
- Integration role: Sets lookup callbacks/sign mode then validates LookupTable and verifies no overlap with value array.
- Risks: Fmt4 transit notes missing range check (`XXX`); control-point validity depends on glyph outline data quality.
- Study notes: Clear example of LookupTable callback pattern reused across gxvalid tables.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvprop.c`
- Purpose: Validates AAT `prop` table (glyph properties like directionality, bracket pairing, floater behavior).
- Important symbols/configuration: property bit masks (`GXV_PROP_*`), `gxv_prop_property_validate`, `gxv_prop_zero_advance_validate`, supported versions `1.0/2.0/3.0`, formats `0/1`.
- Dependencies: `gxvalid.h`, `gxvcommn.h`, glyph loading (`FT_Load_Glyph`), glyph ID validation helpers, lookup-table validator for format 1.
- Integration role: Validates default property and optional per-glyph lookup-driven overrides.
- Risks: Validation can trigger glyph loads for floater bits (performance and dependency on loader behavior); some spec-era constraints are hard-coded and intentionally strict.
- Study notes: Combines bitfield policy checks with runtime glyph metric checks, making it more semantic than pure offset/bounds validators.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvtrak.c`
- Purpose: Validates AAT `trak` table (tracking adjustments across sizes), including horizontal/vertical trackData blocks.
- Important symbols/configuration: `GXV_trak_DataRec` (`trackValueOffset_min/max`), `gxv_trak_trackData_validate`, `gxv_trak_trackTable_validate`, required version `0x00010000`, format `0`, 32-bit offset alignment checks.
- Dependencies: `gxvalid.h`, `gxvcommn.h`, name table validator (`gxv_sfntName_validate`), overlap detector macros (`GXV_ODTECT` suite).
- Integration role: Parses top-level header, validates optional horiz/vert data sections, and checks region overlaps for structural soundness.
- Risks: Duplicate track-value detection only logs trace; short trackValue arrays may only trace in some paths before later checks; heavy reliance on offset correctness from untrusted data.
- Study notes: Good reference for gxvalid’s overlap-detection pattern (`gxv_odtect_add_range` + final `gxv_odtect_validate`).

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/module.mk`
- Purpose: Registers gxvalid as a FreeType module in build-time module list generation.
- Important symbols/configuration: `FTMODULE_H_COMMANDS += GXVALID_MODULE`, macro body emits `gxv_module_class` and description string.
- Dependencies: FreeType build macro framework (`OPEN_DRIVER`, `ECHO_DRIVER`, etc.).
- Integration role: Ensures module metadata is emitted into generated module registry headers.
- Risks: Mostly build-system glue; failures typically surface as missing module registration, not runtime validator bugs.
- Study notes: Pairs with `rules.mk`; this file is about registration, not compilation units.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/rules.mk`
- Purpose: Defines gxvalid compilation rules, source/header lists, and object integration for single/multi build modes.
- Important symbols/configuration: `GXV_DIR`, `GXV_COMPILE`, `GXV_DRV_SRC`, `GXV_DRV_H`, `GXV_DRV_OBJ_M`, `GXV_DRV_OBJ_S`, pattern rules, `DRV_OBJS_S/M` append.
- Dependencies: Top-level FreeType make variables (`SRC_DIR`, `OBJ_DIR`, `FREETYPE_H`, compiler flags/macros).
- Integration role: Brings all gxvalid C files (including `gxvmorx*.c`, `gxvopbd.c`, `gxvprop.c`, `gxvtrak.c`) into build outputs.
- Risks: Source list drift can silently omit validators; single-object rule depends on aggregate file `gxvalid.c` staying in sync with per-file set.
- Study notes: This is the authoritative inventory for gxvalid translation units in this tree.

