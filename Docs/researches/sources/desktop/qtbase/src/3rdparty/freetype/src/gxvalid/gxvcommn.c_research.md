# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvcommn.c

Source group: `group-013926-e7ff8b2b9160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/README`
- **Purpose:** Design/behavior spec for `gxvalid`, FreeType’s TrueType GX/AAT validator module.
- **Important symbols/config:** Documents supported tables (`bsln`, `feat`, `just`, `kern`, `lcar`, `mort`, `morx`, `opbd`, `prop`, `trak`), unsupported tables, and validation levels (`FT_VALIDATE_DEFAULT`, `TIGHT`, `PARANOID`) behavior.
- **Dependencies:** Conceptual dependency on FreeType validator framework (`ftvalid`) and Apple GX/AAT table specs.
- **Integration role:** Defines intended contract: validate font layout metadata before layout/render logic; explains permissive error handling strategy aligned with Apple tools.
- **Risks:** Explicitly states algorithmic limits (can’t prove state-machine termination/reachability/conflict resolution across features); `kern` dialect heuristics are inherently ambiguous.
- **Study notes:** Use this as the ground truth for why code often warns/continues instead of failing hard.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvalid.c`
- **Purpose:** Single-object compilation unit that aggregates all gxvalid implementation files.
- **Important symbols/config:** `#define FT_MAKE_OPTION_SINGLE_OBJECT`; includes all `gxv*.c` bodies.
- **Dependencies:** Build-time dependence on all validator source units.
- **Integration role:** Lets FreeType build gxvalid as one translation unit (common in FreeType module builds).
- **Risks:** Include-order coupling; any static symbol collision or macro side effect can break build/debugging.
- **Study notes:** No runtime logic here; treat as build glue.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvalid.h`
- **Purpose:** Public internal interface for gxvalid validators.
- **Important symbols/config:** Prototypes for table validators (`gxv_feat_validate`, `gxv_mort_validate`, etc.) and classic kern path (`gxv_kern_validate_classic`).
- **Dependencies:** `gxverror.h` must precede `ftvalid.h`; includes FreeType internal stream/validator APIs.
- **Integration role:** Shared contract between module entry (`gxvmod.c`) and per-table validators.
- **Risks:** Order-sensitive include dependency on error prefixing.
- **Study notes:** Start here for validator entrypoints.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvbsln.c`
- **Purpose:** Validator for AAT `bsln` (baseline) table.
- **Important symbols/config:** `GXV_BSLN_VALUE_COUNT=32`, `GXV_BSLN_VALUE_EMPTY=0xFFFF`; format handlers 0..3; `defaultBaseline` checks.
- **Dependencies:** Uses common lookup/state helpers from `gxvcommn.h` and glyph/control-point checks.
- **Integration role:** Ensures baseline mappings and optional lookup mappings are structurally valid.
- **Risks:** Lookup fmt4 offset transit comments “XXX: check range?” indicate partial trust in table-internal offsets; strictness depends on validation level.
- **Study notes:** Good example of per-format dispatch + shared lookup validator callbacks.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvcommn.c`
- **Purpose:** Shared validation primitives (offset sizing, lookup-table parsers, state tables, overlap detection, glyph/control-point/name checks).
- **Important symbols/config:** `gxv_LookupTable_validate` (formats 0/2/4/6/8), `gxv_StateTable_validate`, `gxv_XStateTable_validate`, `gxv_BinSrchHeader_validate`, `gxv_odtect_validate`.
- **Dependencies:** Core FreeType parsing/macros (`FT_NEXT_*`, `ft_qsort`, glyph loader, SFNT-name APIs).
- **Integration role:** Central infrastructure all concrete table validators rely on.
- **Risks:** 
  - `gxv_glyphid_validate` checks `num_glyphs < gid` (not `<=`), so `gid == num_glyphs` can slip.
  - `gxv_array_getlimits_ushort` casts min/max updates to `FT_Byte`, risking truncation for values >255.
  - overlap-debug message branch in `gxv_odtect_validate` appears inverted (`name` nullness vs `%s` use).
- **Study notes:** Most behavior differences by validation level (`PARANOID`) are implemented here.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvcommn.h`
- **Purpose:** Shared types/macros/prototypes for gxvalid internals.
- **Important symbols/config:** `GXV_ValidatorRec`, lookup callback types, state-table callback types, `GXV_LIMIT_CHECK`, `GXV_SET_ERR_IF_PARANOID`, overlap-detection helpers.
- **Dependencies:** FreeType debug/name APIs and internal validator contracts.
- **Integration role:** Defines the extensible callback-driven validator architecture used by all table modules.
- **Risks:** Macro-heavy API can hide control flow and side effects; correctness depends on disciplined `p/limit` usage.
- **Study notes:** Understanding `GXV_ValidatorRec` is key to following cross-file data flow.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxverror.h`
- **Purpose:** Declares gxvalid-specific error namespace by rebasing FreeType error macros.
- **Important symbols/config:** `FT_ERR_PREFIX GXV_Err_`, `FT_ERR_BASE FT_Mod_Err_GXvalid`.
- **Dependencies:** `ftmoderr.h`, `fterrors.h`.
- **Integration role:** Ensures thrown validator errors map to module-specific codes.
- **Risks:** Include-order sensitive due to `#undef FTERRORS_H_`.
- **Study notes:** Thin but critical for error identity and reporting.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvfeat.c`
- **Purpose:** Validator for AAT `feat` table (feature registry + settings metadata).
- **Important symbols/config:** Feature-flag masks (`EXCLUSIVE`, `DYNAMIC_DEFAULT`, etc.); checks against `gxv_feat_registry`.
- **Dependencies:** `gxvfeat.h` registry, SFNT-name validator, common bounds checks.
- **Integration role:** Verifies feature declarations/settings consistency and name-index references before shaping logic consumes them.
- **Risks:** Offset handling depends on `reserved_size` math; semantic correctness relies on static registry freshness.
- **Study notes:** Shows strong spec-based checks plus level-dependent tolerance for registry mismatches.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvfeat.h`
- **Purpose:** Static Apple feature registry data for `feat` validation.
- **Important symbols/config:** `GX_Feature_RegistryRec`, `gxv_feat_registry[]`, `gxv_feat_registry_length`.
- **Dependencies:** Generated from `gxvfgen.c` workflow.
- **Integration role:** Canonical lookup for feature existence/reserved/exclusive/setting-count checks.
- **Risks:** Hardcoded data can drift from Apple registry updates; duplicated/alias feature IDs are intentional but require care.
- **Study notes:** Data-heavy file; correctness of `gxv_feat_validate` semantics depends on this table.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvfgen.c`
- **Purpose:** Stand-alone generator for feature-registry initializer used in `gxvfeat.h`.
- **Important symbols/config:** `FEATREG_MAX_SETTING`, `featreg_table[]`, printing of `{existence,reserved,exclusive,nSettings}` rows.
- **Dependencies:** C stdio/string only; not linked into libfreetype.
- **Integration role:** Tooling source-of-truth for regenerating registry snapshots.
- **Risks:** Manual constant (`FEATREG_MAX_SETTING`) can become stale; generator output must be intentionally propagated.
- **Study notes:** Useful for auditing why registry rows look the way they do.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvjust.c`
- **Purpose:** Validator for AAT `just` table (justification behaviors, class tables, postcomp actions).
- **Important symbols/config:** Tracks min/max offsets for WDC/PC lookup outputs; validates action subrecord types 0/1/2/4/5; uses `GXV_ODTECT` for overlap checks.
- **Dependencies:** Heavy use of lookup/state-table infrastructure and SFNT name/glyph checks.
- **Integration role:** Validates complex multi-part just data (lookup + optional clusters/actions/state table).
- **Risks:** 
  - likely typo bugs in offset min tracking (`pc_offset_min` and `wdc_offset_min` comparisons use `_max`).
  - many warnings-only paths unless paranoid.
- **Study notes:** One of the most structurally complex validators; good for studying overlap-detection pattern.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvkern.c`
- **Purpose:** Validator for `kern` table across Apple/Microsoft dialects (classic/new formats).
- **Important symbols/config:** Dialect/version enums; coverage interpreters; per-format validators (0/1/2/3); `gxv_kern_validate_generic`.
- **Dependencies:** Common state-table/lookup helpers, FreeType `FT_VALIDATE_*` dialect flags.
- **Integration role:** Bridges historically divergent `kern` formats with heuristics; supports both general gxvalid path and classic-kern-only service.
- **Risks:** Dialect auto-detection is heuristic and ambiguous by design; misclassification can hide or misreport issues.
- **Study notes:** Direct implementation of README’s kern history/dialect discussion.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvlcar.c`
- **Purpose:** Validator for AAT `lcar` table.
- **Important symbols/config:** `format`-dependent partial validation; lookup callback resolves offset-to-data lists.
- **Dependencies:** Uses glyph control-point validation and lookup format 4 transit.
- **Integration role:** Ensures ligature caret data maps to valid glyph/control-point structures.
- **Risks:** Several range checks are implicit/partial (comments indicate uncertainty); relies on root table bounds.
- **Study notes:** Another lookup-callback-driven validator, but with nested offset indirection.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmod.c`
- **Purpose:** Module/service integration for gxvalid inside FreeType.
- **Important symbols/config:** `gxv_validate` table load/validate/set pipeline; `classic_kern_validate`; service descriptors `FT_SERVICE_ID_GX_VALIDATE` and `FT_SERVICE_ID_CLASSICKERN_VALIDATE`; `gxv_module_class`.
- **Dependencies:** FreeType SFNT loading, validator framework, service registry.
- **Integration role:** Runtime entrypoint exposed by FreeType module system; owns memory lifecycle for loaded table blobs.
- **Risks:** Any per-table validator failure frees all loaded tables; callers must respect ownership of returned buffers.
- **Study notes:** Best file for understanding how consumers invoke gxvalid via FreeType services.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmod.h`
- **Purpose:** Declares module class symbol for gxvalid.
- **Important symbols/config:** `FT_EXPORT_VAR( const FT_Module_Class ) gxv_module_class`.
- **Dependencies:** `ftmodapi.h`.
- **Integration role:** Header bridge for FreeType module registration.
- **Risks:** Minimal; purely declarative.
- **Study notes:** Companion to `gxvmod.c` only.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmort.c`
- **Purpose:** Top-level validator for `mort` chains/subtables.
- **Important symbols/config:** Feature validation against `gxv_feat_registry`; subtable dispatch for types 0/1/2/4/5; version check `0x00010000`.
- **Dependencies:** `gxvmort.h`, `gxvfeat.h`, shared helpers.
- **Integration role:** Validates classic GX morphing chains and delegates to type-specific logic.
- **Risks:** `IS_GXV_MORT_FEATURE_OFF` macro in header uses OR semantics, making terminal “feature off” check weak.
- **Study notes:** Core orchestration layer for mort-specific subtype files.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmort.h`
- **Purpose:** Common mort definitions and subtype validator declarations.
- **Important symbols/config:** `GXV_mort_featureRec`, `GXV_MORT_FEATURE_OFF`, `IS_GXV_MORT_FEATURE_OFF`, subtype function prototypes.
- **Dependencies:** `gxvalid.h`, `gxvcommn.h`, SFNT names.
- **Integration role:** Shared contract across `gxvmort*.c`.
- **Risks:** Off-feature macro logic (`||`) likely too permissive for strict sentinel equivalence.
- **Study notes:** Check macro semantics before relying on “feature-array termination” guarantees.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmort0.c`
- **Purpose:** `mort` type0 (Indic rearrangement) state-table validator.
- **Important symbols/config:** Verb message table `GXV_Mort_IndicScript_Msg`; entry flag decoding (`markFirst`, `dontAdvance`, `markLast`, `verb`).
- **Dependencies:** Uses generic `gxv_StateTable_validate`.
- **Integration role:** Adds type0-specific semantic checks on state-entry flags.
- **Risks:** Mostly flag-consistency checks; behavior-validation limits still apply (state-machine execution not simulated).
- **Study notes:** Clean example of state-table callback specialization.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmort1.c`
- **Purpose:** `mort` type1 (contextual substitution) validator.
- **Important symbols/config:** Extra `substitutionTable` offset in state-table optdata; entry glyphOffset split into `markOffset/currentOffset`.
- **Dependencies:** Shared offset-length setup + state-table parser.
- **Integration role:** Validates modified state-table layout and substitution-table gid bounds.
- **Risks:** Range derivation for allowed destination gids is heuristic; comments indicate TODOs around class-table cross-checks.
- **Study notes:** Demonstrates custom subtable boundary setup with `gxv_set_length_by_ushort_offset`.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmort2.c`
- **Purpose:** `mort` type2 (ligature substitution) validator.
- **Important symbols/config:** Tracks `ligActionTable/componentTable/ligatureTable` offsets and lengths; validates ligAction offsets and ligature gids.
- **Dependencies:** State-table with custom optdata and subtable setup; shared 32-bit alignment checks.
- **Integration role:** Verifies linked substructures used by ligature state machine.
- **Risks:** Several checks are bounds/consistency only; full behavioral validity of ligature actions is not established.
- **Study notes:** Good reference for multi-offset subtable partitioning + overlap risk management.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmort4.c`
- **Purpose:** `mort` type4 (non-contextual substitution) validator via lookup table.
- **Important symbols/config:** Lookup value validator ensures destination gid validity; custom fmt4 transit for offset indirection.
- **Dependencies:** Generic lookup-table validator.
- **Integration role:** Simple mapping validator compared to state-machine-based types.
- **Risks:** Transit path includes “XXX: check range?” comment; relies on surrounding bounds checks.
- **Study notes:** Minimal subtype; mostly a configured call into common lookup logic.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmort5.c`
- **Purpose:** `mort` type5 (contextual glyph insertion) validator.
- **Important symbols/config:** State-table with insertion lists referenced by entry glyph offsets; insertion count/list parsing.
- **Dependencies:** Generic state-table plus custom entry callback.
- **Integration role:** Validates insertion list references and basic boundaries.
- **Risks:** Insertion-list region isn’t explicitly declared in format; validator falls back to broad state-table range and warns on overlap.
- **Study notes:** Shows limitations when format lacks explicit subtable boundaries.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmorx.c`
- **Purpose:** Top-level validator for `morx` (extended morph) table.
- **Important symbols/config:** version `0x00020000`; chain/subtable loop with 32-bit fields; subtable dispatch types 0/1/2/4/5.
- **Dependencies:** `gxvmorx.h` plus reused mort feature-array and coverage interpretation logic.
- **Integration role:** Extended counterpart to `mort` using 32-bit chain/subtable metadata.
- **Risks:** Converts `nSubtables` to `FT_UShort` after range check; still structurally strict but behavior-level limits remain.
- **Study notes:** Architecturally mirrors `gxvmort.c` with wider field sizes.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/gxvalid/gxvmorx.h`
- **Purpose:** Declarations for `morx` subtype validators.
- **Important symbols/config:** Prototypes for type0/1/2/4/5 handlers.
- **Dependencies:** `gxvalid`, `gxvcommn`, `gxvmort` shared contracts.
- **Integration role:** Interface glue between top-level morx validator and subtype implementations.
- **Risks:** Minimal; declarative.
- **Study notes:** Use with `gxvmorx.c` to navigate subtype entrypoints.

