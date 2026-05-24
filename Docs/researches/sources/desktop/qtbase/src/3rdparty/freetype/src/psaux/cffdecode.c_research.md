# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/cffdecode.c

Source group: `group-013935-7e4b8c5594c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/afmparse.c`
- **Purpose:** Implements AFM (Adobe Font Metrics) parsing for Type1/CFF support when `T1_CONFIG_OPTION_NO_AFM` is not set.
- **Important symbols/config:** `AFM_StreamRec` cursor/status state machine; token enum/table (`AFM_Token`, `afm_key_table`); public parser ops `afm_parser_init/done/parse`, `afm_parser_read_vals`, `afm_parser_next_key`; section parsers (`afm_parse_track_kern`, `afm_parse_kern_pairs`, `afm_parse_kern_data`).
- **Dependencies:** FreeType memory/error macros (`FT_NEW`, `FT_QNEW_ARRAY`, `FT_THROW`, `FT_FREE`), numeric conversion helpers (`PS_Conv_ToInt`, `PS_Conv_ToFixed`), AFM/PS types from `psaux.h`.
- **Integration role:** Produces `AFM_FontInfo` kerning and global font metric fields consumed by higher Type1/CFF text layout code.
- **Risks:** Mostly fail-fast with `Syntax_Error`; rough line-length sanity checks can reject malformed/truncated data; partial section support (many AFM keys ignored); memory ownership of parsed strings/arrays must be handled correctly by callers.
- **Study notes:** Parsing is line/column based (`;` as pseudo-column separator). `KernPairs` are sorted (`ft_qsort`) by packed `(index1,index2)` for lookup efficiency.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/afmparse.h`
- **Purpose:** Declares AFM parser API and value marshaling types.
- **Important symbols/config:** `AFM_ValueType_`, `AFM_ValueRec` union, `AFM_MAX_ARGUMENTS` (5), parser lifecycle and read helpers.
- **Dependencies:** `psaux.h` for `AFM_Parser`, FreeType scalar types/macros.
- **Integration role:** Contract used by `psauxmod.c` to expose AFM parser through module function tables.
- **Risks:** Caller must match expected value types and manage allocated string/name outputs from `afm_parser_read_vals`.
- **Study notes:** `afm_parser_next_key` supports both next-line and next-column key scanning; that behavior drives all higher parsing.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/cffdecode.c`
- **Purpose:** Implements CFF Type2 decoder utilities and (under `CFF_CONFIG_OPTION_OLD_ENGINE`) full old-engine charstring interpreter.
- **Important symbols/config:** `cff_compute_bias`; `cff_lookup_glyph_by_stdcharcode`; old-engine opcode enum + arg-count table; `cff_operator_seac`; `cff_decoder_parse_charstrings` (old engine); always-available setup APIs `cff_decoder_init` and `cff_decoder_prepare`.
- **Dependencies:** FreeType calc/debug/service headers, `psobjs.h`, CFF loader service (`FT_Service_CFFLoad`), glyph loader APIs, callbacks for glyph charstring fetch/free.
- **Integration role:** Bridges parsed CFF structures to glyph outline decoding; handles CID subfont selection and local/global subr bias setup.
- **Risks:** Old engine has deep stack/subr recursion and many syntax/stack checks; invalid legacy Type1-like opcodes are tolerated in some paths; `seac` composition depends on charset/encoding correctness.
- **Study notes:** In modern builds, cf2 path likely dominates parsing, but init/prepare and charset lookup remain core glue.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/cffdecode.h`
- **Purpose:** Declares CFF decoder entry points.
- **Important symbols/config:** `cff_decoder_init`, `cff_decoder_prepare`, `cff_lookup_glyph_by_stdcharcode`, and optional old-engine `cff_decoder_parse_charstrings`.
- **Dependencies:** `psaux.h` CFF/decoder types.
- **Integration role:** Used by `psauxmod.c` function tables and `psft.c` glue.
- **Risks:** Build-time divergence (`CFF_CONFIG_OPTION_OLD_ENGINE`) changes available execution path.
- **Study notes:** API separates one-time decoder setup from per-glyph preparation.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/module.mk`
- **Purpose:** Build-system registration snippet for the `psaux` module.
- **Important symbols/config:** `PSAUX_MODULE` macro emits `psaux_module_class` and textual module description.
- **Dependencies:** FreeType module-generation make macros (`OPEN_DRIVER`, `ECHO_DRIVER`, etc.).
- **Integration role:** Ensures psaux helper module is linked/registered in FreeType builds.
- **Risks:** Minimal runtime risk; incorrect make integration would hide module registration.
- **Study notes:** Pure build metadata, no parsing/rendering logic.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psarrst.c`
- **Purpose:** Generic dynamically-growing array stack used by Adobe CF2 code.
- **Important symbols/config:** `cf2_arrstack_init/finalize`, `cf2_arrstack_setCount`, `cf2_arrstack_push`, `cf2_arrstack_getPointer`; internal reallocator `cf2_arrstack_setNumElements`.
- **Dependencies:** FreeType memory macros (`FT_QREALLOC`, `FT_FREE`, `FT_MEM_COPY`), shared error propagation via `CF2_SET_ERROR`.
- **Integration role:** Utility container for interpreter/hinting internals that need resizable typed storage.
- **Risks:** Overflow checks exist, but misuse of `sizeItem` or external pointer lifetime can still cause logic bugs; truncation on shrink sets `Stack_Overflow`.
- **Study notes:** Error model is “first error wins” via shared `FT_Error*`.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psarrst.h`
- **Purpose:** Public struct/API declaration for `CF2_ArrStack`.
- **Important symbols/config:** Non-opaque `CF2_ArrStackRec` fields (`sizeItem`, `allocated`, `count`, `ptr`, etc.); basic stack/list operations.
- **Dependencies:** `pserror.h` and FreeType types.
- **Integration role:** Shared low-level container contract across CF2 components.
- **Risks:** Struct is mutable by clients; invariant violations are possible if fields are edited directly.
- **Study notes:** Comment explains non-opaque design to allow stack allocation by clients.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psaux.c`
- **Purpose:** Single-object amalgamation unit for psaux (`FT_MAKE_OPTION_SINGLE_OBJECT`).
- **Important symbols/config:** Includes all module source files directly (`afmparse.c`, `cffdecode.c`, CF2 files, etc.).
- **Dependencies:** Build mode requiring single compilation unit.
- **Integration role:** Alternative build path reducing object count; centralizes psaux compilation.
- **Risks:** ODR/include-order sensitivity in single-object builds; macro interactions across included C files.
- **Study notes:** No logic itself; only compile aggregation.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psauxerr.h`
- **Purpose:** Defines PSaux module-specific error namespace.
- **Important symbols/config:** `FT_ERR_PREFIX PSaux_Err_`, `FT_ERR_BASE FT_Mod_Err_PSaux`, then includes `fterrors.h`.
- **Dependencies:** FreeType error framework.
- **Integration role:** Makes `FT_THROW(...)` in psaux resolve to module-scoped codes.
- **Risks:** Macro-order dependent; wrong include sequencing can produce incorrect error mappings.
- **Study notes:** Standard FreeType pattern for module error domains.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psauxmod.c`
- **Purpose:** Wires all psaux helper function tables and defines `psaux_module_class`.
- **Important symbols/config:** Callback tables for parsers/builders/decoders (`ps_parser_funcs`, `t1_decoder_funcs`, `cff_decoder_funcs`, etc.); optional `afm_parser_funcs`; `PSAux_Interface` instance.
- **Dependencies:** Implementations from `psobjs`, `t1decode`, `t1cmap`, `cffdecode`, `psft`; compile flags for AFM and old engine.
- **Integration role:** Central dispatch interface consumed by Type1/CFF drivers through FreeType module API.
- **Risks:** ABI/function-table mismatch risk if signatures drift; behavior changes under config flags.
- **Study notes:** New CF2 charstring parser is always plugged (`cf2_decoder_parse_charstrings`) as primary parse entry in both T1 and CFF tables.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psauxmod.h`
- **Purpose:** Declares exported callback tables and module class symbol.
- **Important symbols/config:** externs for `cff_builder_funcs`, `ps_builder_funcs`, `t1_cmap_classes`, optional `afm_parser_funcs`, `cff_decoder_funcs`; `FT_DECLARE_MODULE(psaux_module_class)`.
- **Dependencies:** `ftmodapi.h`, `psaux.h`.
- **Integration role:** Link-time contract for psaux module registration/use.
- **Risks:** Mostly header/API drift risks.
- **Study notes:** Thin declaration-only companion to `psauxmod.c`.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psblues.c`
- **Purpose:** Computes and applies blue-zone hinting behavior for CF2.
- **Important symbols/config:** `cf2_blues_init` builds zones from BlueValues/OtherBlues and family zones; synthetic em-box heuristic for CJK (`LanguageGroup==1`); overshoot suppression/boost; `cf2_blues_capture` locks hint edges to zones.
- **Dependencies:** Font/private-dict accessors from `psft.c`, hint structures (`pshints.h`), fixed math helpers/macros.
- **Integration role:** Core horizontal alignment logic in Adobe-style hinting pipeline.
- **Risks:** Heuristic-heavy behavior can affect glyph shape at small ppem; TODOs indicate incomplete zone separation handling; depends on accurate private dict values.
- **Study notes:** Boost logic is explicitly tuned (0.6 threshold) and disabled when stem darkening already active.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psblues.h`
- **Purpose:** Declares blue-zone data structures/constants and capture API.
- **Important symbols/config:** hint flags (`CF2_GhostBottom`, `CF2_Locked`, etc.), synthetic em-box defaults (`CF2_ICF_Top/Bottom`), `CF2_MIN_COUNTER`, `CF2_BlueRec`, `CF2_BluesRec`, zone count limits.
- **Dependencies:** `psglue.h` shared CF2 types.
- **Integration role:** Shared schema for hint edge alignment state across CF2 hinting code.
- **Risks:** Fixed limits (`7+5` zones) assume spec-conformant data; out-of-range input must be validated earlier.
- **Study notes:** Header comments give the best conceptual model of capture/flat-edge semantics.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psconv.c`
- **Purpose:** Numeric/string conversion and decoding utilities for PostScript/CFF parsing.
- **Important symbols/config:** char-to-digit lookup tables (ASCII/EBCDIC); `PS_Conv_Strtol`, `PS_Conv_ToInt`, `PS_Conv_ToFixed`; `PS_Conv_ASCIIHexDecode`; `PS_Conv_EexecDecode`.
- **Dependencies:** FreeType math/div helpers, PS whitespace macros (`IS_PS_SPACE`), error/trace infra.
- **Integration role:** Shared low-level parser primitives used by AFM/Type1/CFF readers.
- **Risks:** Saturation/underflow behavior can silently clamp to limits; parsing stops on non-digit/encoding boundary chars; base/radix edge cases rely on caller discipline.
- **Study notes:** `ToInt` supports PostScript radix form (`base#number`), and `ToFixed` handles scientific notation with bounded exponent.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psconv.h`
- **Purpose:** Declares conversion/decode helper API.
- **Important symbols/config:** Function prototypes for integer/fixed parsing and ASCIIHex/eexec decoding.
- **Dependencies:** `psaux.h` types.
- **Integration role:** Shared header for parser components.
- **Risks:** Caller must pass valid cursor/limit ranges and output buffer sizes.
- **Study notes:** `PS_Conv_StringDecode` exists but is disabled (`#if 0`).

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/pserror.c`
- **Purpose:** Minimal CF2 error propagation helper implementation.
- **Important symbols/config:** `cf2_setError` only sets when current error is clear.
- **Dependencies:** `pserror.h`, `psft.h`.
- **Integration role:** Enforces “first error wins” policy across cooperating CF2 objects.
- **Risks:** Later errors are intentionally dropped; debugging may need first-failure capture.
- **Study notes:** Central to shared-error model used in stack/container/hint objects.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/pserror.h`
- **Purpose:** CF2 error namespace and error-handling conventions/macros.
- **Important symbols/config:** `FT_ERR_PREFIX CF2_Err_`, `FT_ERR_BASE FT_Mod_Err_CF2`, `CF2_SET_ERROR` macro.
- **Dependencies:** FreeType error framework headers and `psft.h`.
- **Integration role:** Standardized error domain for Adobe CF2 code integrated into FreeType.
- **Risks:** Macro include-order sensitivity similar to other FreeType error headers.
- **Study notes:** Header comments document intended Java-like exception propagation style in C.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psfixed.h`
- **Purpose:** Fixed-point numeric type/macro definitions for CF2.
- **Important symbols/config:** `CF2_Fixed` (16.16), `CF2_Frac` (2.30), conversion/rounding/abs/floor/fraction macros, numeric bounds constants, `CF2_NumberType`.
- **Dependencies:** FreeType integer types/macros.
- **Integration role:** Mathematical foundation used throughout CF2 interpreter/hinter.
- **Risks:** Shift/cast behavior depends on careful unsigned conversions; precision and overflow constraints are caller-managed.
- **Study notes:** Macros explicitly account for C89 signed-shift portability issues.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psfont.c`
- **Purpose:** CF2 font-instance logic: transform-dependent setup, stem darkening, blue-zone prep, and glyph outline generation.
- **Important symbols/config:** `cf2_computeDarkening` (piecewise darkening curve from `darkenParams`), `cf2_font_setup` (cache invalidation on subfont/ppem/transform/variation changes), `cf2_getGlyphOutline`.
- **Dependencies:** `psft` accessors, `psintrp` charstring interpreter, `psblues` alignment, variation support via `TT_CONFIG_OPTION_GX_VAR_SUPPORT`.
- **Integration role:** High-level per-glyph orchestration layer between decoder state and interpreter output.
- **Risks:** Heuristic and parameter-heavy behavior (darkening, winding retry) can alter rendering; variation blend reparsing paths are conditional and stateful.
- **Study notes:** Maintains a “cache of one” style setup keyed by subfont/ppem/transform to avoid recomputation per glyph.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psfont.h`
- **Purpose:** Declares `CF2_FontRec` state and glyph-outline API.
- **Important symbols/config:** stack/subr/storage limits (`CF2_OPERAND_STACK_SIZE`, `CF2_MAX_SUBR`, `CF2_STORAGE_SIZE`); large state struct for transform, variation, darkening, blue zones, decoder linkage.
- **Dependencies:** CFF service headers, `psft.h`, `psblues.h`.
- **Integration role:** Shared in-memory model for CF2 rendering session across calls.
- **Risks:** Complex mutable state; stale cached fields can cause subtle rendering bugs if update triggers are missed.
- **Study notes:** `CF2_MAX_SUBR` intentionally exceeds spec to tolerate real-world fonts.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psft.c`
- **Purpose:** Glue layer connecting FreeType `PS_Decoder`/glyph loader with Adobe CF2 interpreter.
- **Important symbols/config:** entry `cf2_decoder_parse_charstrings`; transform safety `cf2_checkTransform`; outline callbacks (`moveTo/lineTo/cubeTo`); numerous accessor helpers for subroutines, blue metrics, widths, seac components.
- **Dependencies:** FreeType driver/glyph APIs, `psfont`, `cffdecode`, optional variation services (`svmm`, `ftmm`), CFF load service.
- **Integration role:** Runtime bridge for both Type1 and CFF charstring execution in CF2 path, including per-face cached instance allocation/finalization.
- **Risks:** Strong dependence on decoder invariants (`current_subfont`, callbacks, charstring bounds); invalid transforms or subr indices map to format errors.
- **Study notes:** For non-hinted outlines, scaling is deferred to outer FreeType flow; CF2 runs at unity-like scale in this path.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psft.h`
- **Purpose:** Declares CF2/FreeType bridge APIs and outline wrapper type.
- **Important symbols/config:** parser entry, accessor functions (subfont/vstore/maxstack/blue metrics/subr buffers/widths), `CF2_OutlineRec`, outline reset/close.
- **Dependencies:** `pstypes`, `psglue`, `psaux.h`.
- **Integration role:** Cross-module contract used by CF2 internals and psaux decoder integration.
- **Risks:** Large surface area; incorrect caller assumptions around buffer ownership (seac components) can leak or double-free.
- **Study notes:** Includes Type1-specific seac helpers distinct from CFF seac path.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psglue.h`
- **Purpose:** Shared CF2 foundational types and callback abstractions.
- **Important symbols/config:** rendering flags (`CF2_FlagsHinted`, `CF2_FlagsDarkened`), path op enum, `CF2_Matrix`, forward typedefs (`CF2_Font`, `CF2_Hint`), callback params and callback vtable (`CF2_OutlineCallbacksRec`).
- **Dependencies:** pulls common headers (`pserror.h`, `psfixed.h`, `psarrst.h`, `psread.h`).
- **Integration role:** Common “language” for CF2 interpreter, hinting, outline emission, and glue code.
- **Risks:** Any ABI/layout change here cascades widely across CF2 modules.
- **Study notes:** `windingMomentum` in callbacks is key for runtime winding-order detection used by darkening logic.

