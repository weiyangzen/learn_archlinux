# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/t1decode.c

Source group: `group-013937-45319357f9ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psread.c`
- **Purpose:** Implements minimal byte-stream reading over a memory region (`CF2_Buffer`) for Adobe CF2/PS parsing code.
- **Important symbols/config:** `CF2_IO_FAIL` test hook (default `0`), `cf2_buf_readByte`, `cf2_buf_isEnd`, `CF2_SET_ERROR(..., Invalid_Stream_Operation)`.
- **Dependencies:** `psread.h` data contract, `pserror.h` error macros, FreeType debug/types from `psft.h` and `ftdebug.h`.
- **Integration role:** Low-level safe read primitive used by higher-level charstring/PS interpreters; centralizes EOF/error behavior.
- **Risks:** Returns `0` both for real byte value and error path; callers must check error/end state. Debug fault-injection path is compile-time only.
- **Study notes:** Error model is pointer-based (`FT_Error*` inside buffer), so ownership/lifetime of that error storage matters.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psread.h`
- **Purpose:** Declares `CF2_BufferRec` and the stream-read API.
- **Important symbols/config:** `CF2_BufferRec { error, start, end, ptr }`, `cf2_buf_readByte`, `cf2_buf_isEnd`.
- **Dependencies:** FreeType core macros/types via outer includes (`FT_BEGIN_HEADER`, `FT_Byte`, `FT_Error`).
- **Integration role:** Shared interface used by psaux CF2 components for bounded in-memory parsing.
- **Risks:** API exposes raw pointers; no internal ownership/size abstraction beyond `start/end`.
- **Study notes:** `start` is kept but unused in `psread.c`; likely used by other modules for offsets or rewinds.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psstack.c`
- **Purpose:** Implements operand stack emulation for CFF/Type1-style numeric operations.
- **Important symbols/config:** `cf2_stack_init/free/count`, typed push/pop (`Int`, `Fixed`), random-access (`getReal`/`setReal`), structural ops (`pop`, `roll`, `clear`), error codes (`Stack_Overflow`, `Stack_Underflow`, `Syntax_Error`).
- **Dependencies:** `psstack.h` types, `psfont.h` numeric conversions (`cf2_intToFixed`, `cf2_fracToFixed`), FreeType alloc macros (`FT_QNEW`, `FT_FREE`), `pserror.h`.
- **Integration role:** Core runtime operand stack for PostScript charstring interpretation and numeric coercion.
- **Risks:** Mixed-type behavior is partly permissive (silent casts in `popFixed/getReal`); potential semantic surprises. `setReal` allows `idx == count`, which may create partially initialized slot usage patterns.
- **Study notes:** `roll` is nontrivial but in-place and O(n) with minimal temporaries; comments document cycle-based algorithm well.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/psstack.h`
- **Purpose:** Defines stack value representation and public stack API.
- **Important symbols/config:** `CF2_StackNumber` union (`CF2_Fixed`, `CF2_Frac`, `CF2_Int`) + `CF2_NumberType`; `CF2_StackRec` storage (`buffer`, `top`, `stackSize`).
- **Dependencies:** FreeType compiler macros/types; numeric and enum types from psaux headers.
- **Integration role:** Contract layer for any psaux interpreter component that manipulates operand stacks.
- **Risks:** Type safety is runtime-tag-based, so misuse propagates to runtime errors or implicit casts.
- **Study notes:** API is intentionally minimal; no bounds-safe iterator helpers beyond `count/get/set`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/pstypes.h`
- **Purpose:** Centralizes psaux numeric type aliases across platform data models.
- **Important symbols/config:** `CF2_UInt` = `FT_UFast`, `CF2_Int` = `FT_Fast`, `CF2_F16Dot16` = `FT_Int32`.
- **Dependencies:** `freetype/freetype.h`.
- **Integration role:** Keeps Adobe CF2 code portable across ILP32/LLP64/LP64 without per-file typedef drift.
- **Risks:** Assumes FreeType base typedef guarantees are respected by all targets.
- **Study notes:** Comments explicitly document supported ABI models; useful when auditing integer-width assumptions.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/rules.mk`
- **Purpose:** Build-system rules for compiling the psaux driver.
- **Important symbols/config:** `PSAUX_DIR`, `PSAUX_COMPILE`, `PSAUX_DRV_SRC`, `PSAUX_DRV_H`, single-object vs multi-object targets (`PSAUX_DRV_OBJ_S/M`).
- **Dependencies:** Global make vars (`SRC_DIR`, `OBJ_DIR`, `FREETYPE_H`, `FT_CFLAGS`, etc.).
- **Integration role:** Registers psaux sources/objects into global driver object lists (`DRV_OBJS_S`, `DRV_OBJS_M`).
- **Risks:** Source/header list maintenance is manual; omissions cause build/link skew.
- **Study notes:** Includes both Adobe CF2 pieces (`psread.c`, `psstack.c`) and Type1/CFF decode sources (`t1decode.c`, `cffdecode.c`).

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/t1cmap.c`
- **Purpose:** Implements Type 1 cmap variants: standard, expert, custom encoding, and synthetic Unicode.
- **Important symbols/config:** CMap class records (`t1_cmap_standard_class_rec`, `...expert...`, `...custom...`, `...unicode...`), init/done/index/next callbacks, helper `psaux_get_glyph_name`.
- **Dependencies:** `t1cmap.h`, `T1_Face` data (`glyph_names`, encoding tables), `FT_Service_PsCMaps` service (`adobe_*`, `unicodes_*`).
- **Integration role:** Bridges Type1 face internals to FreeType’s generic cmap API.
- **Risks:** Standard/expert lookup is O(256 * num_glyphs) worst-case due to linear glyph-name scans. Correctness depends on `psnames` service availability and encoding table invariants.
- **Study notes:** Unicode cmap is service-driven; if `unicodes_init` missing, returns `Unimplemented_Feature` cleanly.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/t1cmap.h`
- **Purpose:** Declares Type1 cmap structs and class records.
- **Important symbols/config:** `T1_CMapStdRec`, `T1_CMapCustomRec`, class exports for standard/expert/custom/unicode.
- **Dependencies:** FreeType internals (`ftobjs.h`, `t1types.h`) and PS naming callback types.
- **Integration role:** Public psaux-internal interface consumed by driver registration and cmap construction code.
- **Risks:** Struct fields directly mirror face internals; invalid face state can surface quickly in callbacks.
- **Study notes:** Custom cmap stores `first/count/indices` only, emphasizing thin wrapper over `type1.encoding`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/t1decode.c`
- **Purpose:** Main Type1 charstring decoding logic, including SEAC composition, subr calls, hint interaction, othersubr handling, and decoder lifecycle.
- **Important symbols/config:**  
  - Operator enum + `t1_args_count` table.  
  - `t1_lookup_glyph_by_stdcharcode_ps` (and old-engine variant).  
  - Compile-time split on `T1_CONFIG_OPTION_OLD_ENGINE`: full outline parser (`t1_decoder_parse_charstrings`) vs metrics parser (`t1_decoder_parse_metrics`).  
  - `t1_decoder_init/done`.
- **Dependencies:** FreeType math/debug/hash/hinting services, `t1decode.h`, `psobjs.h`, `psauxerr.h`, builder/hinter callbacks, PS names service.
- **Integration role:** Central execution engine translating encrypted/decrypted Type1 charstrings into metrics, outlines, composite subglyph setup, and hint application.
- **Risks:** High-complexity state machine with manual stack/zone pointer arithmetic; sensitive to malformed fonts. Many paths rely on strict operand counts and parser state. Security-critical bounds checks exist (stack, subr depth, buildchar index), so regressions here are high impact.
- **Study notes:** The code documents historical/interoperability quirks (othersubr semantics, `setcurrentpoint`, large-int + `div` handling) and contains explicit robustness checks for odd real-world fonts.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/psaux/t1decode.h`
- **Purpose:** Declares Type1 decoder external entry points and conditional parser APIs.
- **Important symbols/config:** `t1_decoder_funcs`, `t1_lookup_glyph_by_stdcharcode_ps`, old-engine exports (`parse_glyph`, `parse_charstrings`) vs new-engine export (`parse_metrics`), `t1_decoder_init/done`.
- **Dependencies:** `psaux.h`, `t1types.h`, compile flag `T1_CONFIG_OPTION_OLD_ENGINE`.
- **Integration role:** Stable declaration boundary for modules invoking Type1 decode/metrics extraction.
- **Risks:** ABI/feature surface changes with `T1_CONFIG_OPTION_OLD_ENGINE`; callers must match build configuration.
- **Study notes:** Header shows that full outline parsing may be delegated elsewhere when old engine is disabled, while psaux still owns initialization and cleanup.

