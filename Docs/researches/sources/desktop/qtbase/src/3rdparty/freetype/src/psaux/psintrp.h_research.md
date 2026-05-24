# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psintrp.h

Source group: `group-013936-25ffedb6d9a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/pshints.c`

**Purpose**
- Implements CF2/CFF hint processing and hinted path emission: builds hint maps, applies blue-zone capture and stem alignment, then maps character-space points to device-space outline callbacks.

**Important symbols / configuration**
- `CF2_HintMoveRec`: deferred second-pass upward adjustments.
- `cf2_hint_init`: expands a `CF2_StemHintRec` into bottom/top edges; handles ghost hints (`-21/-20`), negative-width fallback, darkening (`darkenY`), reuse of prior DS positions.
- Hint predicates/flags: `cf2_hint_isTop/Bottom/Pair/Locked/Synthetic`, `cf2_hint_lock`.
- `cf2_hintmap_build`: core map construction (initial vs runtime map), mask-driven hint activation, synthetic em-box/origin hints, blue capture, final `cf2_hintmap_adjustHints`.
- `cf2_hintmap_adjustHints`: two-pass pixel-boundary alignment with non-overlap/counter constraints.
- `cf2_glyphpath_*`: state machine for move/line/curve/close, one-element queue for darkening joins, intersection/miter handling, coordinate transform through inner+outer matrices.

**Dependencies**
- Internal headers: `psglue.h`, `psfont.h`, `pshints.h`, `psintrp.h`, `psft.h`.
- Uses `CF2_ArrStack`, `CF2_HintMask`, blue-zone capture (`cf2_blues_capture`), FreeType fixed math/macros (`FT_MulFix`, `FT_DivFix`, `ADD_INT32`…).

**Integration role**
- Called by interpreter layer (`psintrp.c`) during charstring execution.
- Produces final geometric primitives via `CF2_OutlineCallbacks` after hinting/darkening and transforms.
- Persists hint placements back into stem arrays for consistency across hint masks/zones.

**Risks / edge cases**
- Multiple documented TODOs: conflicts across captured hints/zones and darkening overlap cases can cause slight path mismatches.
- Duplicate/overlapping hints are dropped with heuristics; behavior can vary by hint ordering.
- Intersection math uses scaled fixed-point approximations; extreme geometry or malformed fonts may trigger fallback/non-intersection path joins.

**Study notes**
- Read flow in this order: `cf2_hintmap_build` → `cf2_hintmap_insertHint` → `cf2_hintmap_adjustHints` → `cf2_glyphpath_pushPrevElem`.
- Track `initialHintMap` vs current `hintMap`; many subtle decisions depend on whether a map is initial/recursive.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/pshints.h`

**Purpose**
- Public/internal contract for CF2 hint structures and glyph-path hinting API used by the interpreter.

**Important symbols / configuration**
- Limits: `CF2_MAX_HINTS=96`, `CF2_MAX_HINT_EDGES=192`.
- `CF2_HintMaskRec`: active-hint bitmap (`isValid`, `isNew`, `bitCount/byteCount`).
- `CF2_StemHintRec`: CS range plus cached DS positions (`used`, `minDS/maxDS`).
- `CF2_HintMapRec`: piecewise CS→DS map (`edge[]`, `scale`, `lastIndex`, `initialHintMap`, `hintMoves`).
- `CF2_GlyphPathRec`: path queue/state + transforms + map snapshots (`hintMap`, `firstHintMap`, `initialHintMap`).

**Dependencies**
- Includes `psft.h`, `pshints.h`-adjacent CF2 types (font, callbacks, blues, arrstack).

**Integration role**
- Shared contract between `psintrp.c` (producer of drawing ops/masks) and `pshints.c` (hint map + outline mapping engine).

**Risks**
- Fixed static limits can reject pathological fonts (too many hints/masks).
- Large state struct (`CF2_GlyphPathRec`) is sensitive to initialization completeness.

**Study notes**
- Map struct fields directly to code paths in `pshints.c`; especially `isValid`, `isNew`, and `lastIndex` behavior.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psintrp.c`

**Purpose**
- Full Adobe-style Type2/CFF (plus Type1 compatibility) charstring interpreter: opcode decode, stack/subr execution, hint-mask handling, and outline generation via `CF2_GlyphPath`.

**Important symbols / configuration**
- Hint-mask API: `cf2_hintmask_init/isValid/isNew/setNew/getMaskPtr/setAll`, `cf2_hintmask_read`.
- Opcode enums for one-byte and escaped operators (`cf2_cmd*`, `cf2_esc*`).
- Helpers:
- `cf2_doStems` (stem extraction + optional width parsing),
- `cf2_doFlex` (flex operators),
- `cf2_doBlend` (CFF2 variation blending).
- Main engine: `cf2_interpT2CharString`.
- Instruction guard: `instructionLimit = 20,000,000`.
- Handles Type1-specific features: `othersubr`, `seac`, `hsbw/sbw`, flex state, initial-map rewind behavior.

**Dependencies**
- Internal FreeType services/math/debug + `psstack.h`, `pshints.h`, `psobjs.h`, `t1decode.h`.
- Uses decoder hooks for subr lookup, blend vectors, seac components, glyph loader state.

**Integration role**
- Central orchestrator: parses charstrings, updates hint/stem state, delegates geometry and hinted transform to `pshints.c`.
- Bridges CFF/CFF2 and Type1 behavior through shared `PS_Decoder` wrapper data.

**Risks / edge cases**
- High complexity mixed with permissive fallback paths (ignore unknown ops, continue after some errors) can hide malformed-font issues.
- Type1 compatibility branches are intricate (othersubrs/result stack/flex sequencing); regressions likely if touched.
- Recursive subr execution guarded but still sensitive to stack depth and invalid data.
- Multiple “spec deviation for compatibility” behaviors (e.g., silently ignored cases) are intentional and fragile.

**Study notes**
- Best reading path: interpreter loop skeleton → width/hint initialization rules → draw ops (`moveto/lineto/curveto`) → hintmask/cntrmask → subroutines → Type1 escape ops.
- Keep separate mental models for CFF2 strictness (`vsindex/blend`) and Type1 legacy handling.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psintrp.h`

**Purpose**
- Declares interpreter-facing API for hint masks and charstring execution.

**Important symbols**
- `cf2_hintmask_*` function family.
- `cf2_interpT2CharString(...)` entry point (font, charstring buffer, callbacks, translation, seac mode, current point, width out-param).

**Dependencies**
- Includes `psft.h`, `pshints.h`.

**Integration role**
- Interface boundary consumed by higher-level decoders that drive CF2 interpretation.

**Risks**
- API has many context-sensitive parameters; caller must supply coherent decoder/font state.

**Study notes**
- Use this header as the minimal map of interpreter services before diving into `psintrp.c`.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psobjs.c`

**Purpose**
- Shared PostScript auxiliary implementation: dynamic PS tables, token/parser utilities, Type1/CFF/PS builder implementations, decoder wrapper setup, Type1→CF2 subfont synthesis, crypto/random helpers.

**Important symbols / configuration**
- Table subsystem: `ps_table_new/add/done/release`, internal `ps_table_realloc`.
- Parser/tokenization:
- whitespace/comment/string/procedure skipping (`skip_*`),
- token APIs (`ps_parser_to_token`, `_to_token_array`),
- field loaders (`ps_parser_load_field`, `_load_field_table`),
- numeric/bytes conversion APIs.
- Builders:
- Type1: `t1_builder_*`,
- CFF: `cff_builder_*`,
- unified wrapper: `ps_builder_*`.
- Decoder bridge: `ps_decoder_init` maps T1/CFF decoder layouts into shared `PS_Decoder`.
- Type1 support helpers: `t1_make_subfont`, `t1_decrypt`, `cff_random` (xorshift RNG).

**Dependencies**
- `psaux` internal headers/modules (`psconv`, `psauxmod`, error headers), glyph loader APIs, driver/hinting engine compile-time options.

**Integration role**
- Foundational utility layer used by both old/new PostScript interpreters and loaders.
- Supplies memory-safe-ish table growth and parser primitives needed for font dictionaries/charstrings.
- Builder code is the sink where interpreted outlines are materialized into `FT_Outline`.

**Risks / edge cases**
- Parser is intentionally permissive in places but errors on delimiter mismatches; malformed fonts may produce partial state.
- Realloc path rebases element pointers; any external stale pointer would be unsafe.
- Multiple duplicated builder variants (T1/CFF/PS) increase maintenance divergence risk.
- Compile-time hinting-engine branches (`*_OLD_ENGINE`) affect coordinate scaling semantics.

**Study notes**
- Treat this file as infrastructure, not just parsing: table memory model + builder contour semantics are critical to final outline integrity.
- Compare `t1_builder_close_contour`, `cff_builder_close_contour`, and `ps_builder_close_contour` for near-duplicate logic and possible drift.

---

## `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psobjs.h`

**Purpose**
- Declaration surface for PS auxiliary subsystems: table/parser/builder/decoder/random helpers.

**Important symbols**
- Function tables: `ps_table_funcs`, `ps_parser_funcs`, `t1_builder_funcs`.
- Exposed APIs for:
- PS table lifecycle,
- parser token/field conversion,
- Type1/CFF/PS builder operations,
- decoder init (`ps_decoder_init`),
- Type1 subfont/decrypt and RNG utilities.

**Dependencies**
- Includes `psaux.h` internal types and `cffotypes.h`.

**Integration role**
- Shared header consumed across PostScript/CFF loader/interpreter modules to bind helper implementations in `psobjs.c`.

**Risks**
- Broad header surface tightly couples many modules; changes can ripple widely.
- Mixed responsibilities (parser + builder + decoder bridge) make interface evolution delicate.

**Study notes**
- Use this as an index of available helper layers when tracing call chains from decoders into parsing and outline construction.

