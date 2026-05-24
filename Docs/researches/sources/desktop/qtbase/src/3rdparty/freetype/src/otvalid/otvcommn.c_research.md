# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvcommn.c

Source group: `group-013932-de8ab1d17b5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/module.mk`
- **Purpose:** Registers the OpenType validator module (`otvalid`) in FreeType’s module list generation.
- **Important symbols/config:** `FTMODULE_H_COMMANDS += OTVALID_MODULE`; `OTVALID_MODULE` expands to driver registration text using `otv_module_class`.
- **Dependencies:** Build-system macros like `OPEN_DRIVER`, `ECHO_DRIVER`.
- **Integration role:** Makes the runtime module discoverable by FreeType’s module framework.
- **Risks:** Build-time only; misregistration would silently drop OT validation service.
- **Study notes:** Pair with `otvmod.c` where `otv_module_class` is defined.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvalid.c`
- **Purpose:** Single-object compilation unit for the whole `otvalid` driver.
- **Important symbols/config:** `FT_MAKE_OPTION_SINGLE_OBJECT` and direct inclusion of all `.c` bodies.
- **Dependencies:** `otvbase.c`, `otvcommn.c`, `otvgdef.c`, `otvgpos.c`, `otvgsub.c`, `otvjstf.c`, `otvmath.c`, `otvmod.c`.
- **Integration role:** Used by single-object build path (`rules.mk`).
- **Risks:** Include-order coupling; symbol collisions become compile-time issues.
- **Study notes:** Compare with multi-object build in `rules.mk`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvalid.h`
- **Purpose:** Internal validator API declarations for OpenType tables.
- **Important symbols/config:** `otv_BASE_validate`, `otv_GDEF_validate`, `otv_GPOS_validate`, `otv_GSUB_validate`, `otv_JSTF_validate`, `otv_MATH_validate`.
- **Dependencies:** `otverror.h` (must precede `ftvalid.h`), `ftvalid.h`, `ftstream.h`.
- **Integration role:** Shared contract across validator implementation files.
- **Risks:** Ordering constraint around error header is easy to break.
- **Study notes:** Note cross-table assumptions in comments (GDEF/JSTF expect validated GSUB/GPOS).

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvbase.c`
- **Purpose:** Validates OpenType `BASE` table structure and offsets.
- **Important symbols/config:** `otv_BASE_validate`; helpers for `BaseCoord`, `MinMax`, `BaseScript`, `Axis`.
- **Dependencies:** `otvalid.h`, `otvcommn.h`; heavy use of `OTV_*` macros.
- **Integration role:** Called from module orchestration after table load.
- **Risks:** `itemVarStore` is explicitly not validated (`XXX` trace); optional offsets can be zeroed in non-paranoid mode.
- **Study notes:** Version handling is strict (major=1, minor 0/1 only).

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvcommn.c`
- **Purpose:** Shared validators/utilities used by GSUB/GPOS/GDEF/JSTF/MATH paths.
- **Important symbols/config:** `otv_Coverage_validate`, `otv_ClassDef_validate`, `otv_Device_validate`, lookup/feature/script validators, many generic format helpers (`otv_x_Ox`, `otv_u_C_x_Ox`, etc.).
- **Dependencies:** `otvcommn.h`; `OTV_Validator` state (`glyph_count`, `lookup_count`, `extra*`, nesting function stack).
- **Integration role:** Core parsing/consistency layer reused by table-specific validators.
- **Risks:** Correctness depends on caller-populated context fields (`extra1/2/3`); malformed semantics may pass if intentionally unchecked by spec comments.
- **Study notes:** Utility function name patterns encode binary layout contracts; learn these first for GSUB/GPOS flow.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvcommn.h`
- **Purpose:** Defines validator state struct, error/limit macros, tracing macros, and shared function prototypes.
- **Important symbols/config:** `OTV_ValidatorRec`, `OTV_LIMIT_CHECK`, `OTV_SIZE_CHECK/32`, `OTV_NEST1/2/3`, `OTV_RUN`.
- **Dependencies:** `otvalid.h`, `ftdebug.h`.
- **Integration role:** Macro framework enabling bounded binary parsing with optional strict/paranoid behavior.
- **Risks:** `OTV_SIZE_CHECK` mutates supposedly const input bytes in non-paranoid mode to sanitize bad optional offsets.
- **Study notes:** Understand `FT_DEBUG_LEVEL_TRACE` dual-mode behavior; many control flows are macro-driven.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otverror.h`
- **Purpose:** Binds OpenType validator to its module-specific FreeType error namespace.
- **Important symbols/config:** `FT_ERR_PREFIX OTV_Err_`, `FT_ERR_BASE FT_Mod_Err_OTvalid`.
- **Dependencies:** `ftmoderr.h`, `fterrors.h`.
- **Integration role:** Ensures thrown validator errors map to OT-valid module error codes.
- **Risks:** Include/macro order sensitive (`FTERRORS_H_` undef pattern).
- **Study notes:** Small but foundational for consistent error reporting.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvgdef.c`
- **Purpose:** Validates OpenType `GDEF` table, including glyph classes, attachments, ligature caret data, mark sets.
- **Important symbols/config:** `otv_GDEF_validate`; helper `otv_MarkGlyphSets_validate`; utility `otv_O_x_Ox`.
- **Dependencies:** `otvalid.h`, `otvcommn.h`; optionally inspects GSUB/GPOS via `otv_GSUBGPOS_have_MarkAttachmentType_flag`.
- **Integration role:** Cross-links GDEF validation with GSUB/GPOS lookup flags for version-0 compatibility behavior.
- **Risks:** “Ugly hack” logic for `MarkAttachClassDef` necessity; `itemVarStore` intentionally unvalidated (`XXX`).
- **Study notes:** Version branches (0/2/3) are nontrivial and include OpenType historical quirks.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvgpos.c`
- **Purpose:** Validates OpenType `GPOS` table and all lookup types (1–9).
- **Important symbols/config:** `otv_GPOS_validate`, `otv_GPOS_subtable_validate`, `otv_gpos_validate_funcs[9]`; key helpers for anchors/value records/pairing/context rules.
- **Dependencies:** `otvalid.h`, `otvcommn.h`, `otvgpos.h`.
- **Integration role:** Main positioning validator, also reused by JSTF (`JstfLookup` delegates to GPOS subtable validator).
- **Risks:** `featureVariations` not validated (`XXX`); correctness depends on precise `extra*` field setup across nested helper calls.
- **Study notes:** Extension lookup recursion (`LookupType 9`) dispatches through `type_funcs`, central to understanding dynamic format validation.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvgpos.h`
- **Purpose:** Header exposing GPOS subtable validator for cross-module use.
- **Important symbols/config:** `otv_GPOS_subtable_validate`.
- **Dependencies:** `OTV_Validator` type from common headers (included by users).
- **Integration role:** Lets JSTF validate GPOS lookup references.
- **Risks:** Thin interface; misuse if validator context not prepared.
- **Study notes:** Used directly in `otvjstf.c`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvgsub.c`
- **Purpose:** Validates OpenType `GSUB` table and lookup types (1–8).
- **Important symbols/config:** `otv_GSUB_validate`, `otv_gsub_validate_funcs[8]`; specific validators for single/multiple/alternate/ligature/context/chain/extension/reverse-chain substitutions.
- **Dependencies:** `otvalid.h`, `otvcommn.h`.
- **Integration role:** Main substitution validator; provides lookup count and structures referenced by GDEF/JSTF.
- **Risks:** `featureVariations` not validated (`XXX`); some glyph/class inputs intentionally not checked per comments (spec-driven tradeoff).
- **Study notes:** SingleSubst format-1 includes wrap-around safety logic for delta substitutions.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvjstf.c`
- **Purpose:** Validates OpenType `JSTF` table with GSUB/GPOS lookup cross-references.
- **Important symbols/config:** `otv_JSTF_validate`, `otv_JstfScript_validate`, `otv_JstfPriority_validate`; `JstfLookupFunc -> otv_GPOS_subtable_validate`.
- **Dependencies:** `otvalid.h`, `otvcommn.h`, `otvgpos.h`; optional GSUB/GPOS table pointers for lookup counts.
- **Integration role:** Ensures JSTF references are bounded against actual lookup counts from GSUB/GPOS.
- **Risks:** Comments note missing deeper checks (`XXX: check lookup types?`).
- **Study notes:** Strong example of validator context reuse via `extra1/extra2`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvmath.c`
- **Purpose:** Validates OpenType `MATH` table (constants, glyph info, variants/constructions).
- **Important symbols/config:** `otv_MATH_validate`; helpers for `MathConstants`, `MathGlyphInfo`, `MathVariants`, `MathKern`.
- **Dependencies:** `otvalid.h`, `otvcommn.h`, `otvgpos.h` (for shared device/coverage logic).
- **Integration role:** Optional math typography validator in the otvalid module.
- **Risks:** Some helper sections suppress trace enter/exit comments; optional-offset checks are pervasive and can sanitize invalid optional offsets in non-paranoid mode.
- **Study notes:** Many loops validate glyph IDs against `glyph_count`, especially in variant assemblies.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvmod.c`
- **Purpose:** Module implementation and service entrypoint that loads and validates requested OpenType tables.
- **Important symbols/config:** `otv_validate` (service function), `otv_load_table`, `otvalid_interface`, `otvalid_services`, `otv_module_class`.
- **Dependencies:** FreeType SFNT APIs (`FT_Load_Sfnt_Table`), validator framework (`ft_validator_init`, `ft_setjmp`), service lookup infra.
- **Integration role:** Bridges external API (`FT_OpenType_Validate` service) to internal per-table validators; controls allocation/lifetime of returned validated buffers.
- **Risks:** MATH buffer is always freed and never returned (“API frozen”); only `FT_VALIDATE_DEFAULT` level used here; glyph count capped at `0xFFFF`.
- **Study notes:** Validation order is BASE/GPOS/GSUB/GDEF/JSTF/MATH, enabling cross-table checks in later stages.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/otvmod.h`
- **Purpose:** Declares exported module class symbol.
- **Important symbols/config:** `FT_EXPORT_VAR( const FT_Module_Class ) otv_module_class`.
- **Dependencies:** `ftmodapi.h`.
- **Integration role:** Consumed by build/module registration (`module.mk`).
- **Risks:** Minimal; symbol visibility/config issues would break module discovery.
- **Study notes:** Pure declaration companion to `otvmod.c`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/otvalid/rules.mk`
- **Purpose:** Make rules for compiling `otvalid` in single-object and multi-object modes.
- **Important symbols/config:** `OTV_DIR`, `OTV_COMPILE`, `OTV_DRV_SRC`, `OTV_DRV_H`, `OTV_DRV_OBJ_M`, `OTV_DRV_OBJ_S`, `OTV_DRV_SRC_S`; appends to `DRV_OBJS_S/M`.
- **Dependencies:** Top-level FreeType build vars/macros (`SRC_DIR`, `OBJ_DIR`, `FREETYPE_H`, compiler flags).
- **Integration role:** Ensures otvalid sources are built and linked into FreeType according to build mode.
- **Risks:** Source/header list drift can break incremental builds or omit files.
- **Study notes:** `otvalid.c` is the single-object aggregation target; multi-object compiles each validator separately.

