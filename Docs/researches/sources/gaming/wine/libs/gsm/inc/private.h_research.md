# Research: sources/gaming/wine/libs/gsm/inc/private.h

Source group: `group-020056-2e088cc3370e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/gsm/inc/gsm.h`
- **Purpose:** Public GSM codec API header (creation/destruction, encode/decode, options) plus core public types.
- **Important symbols/config:**
  - `gsm` as opaque `struct gsm_state *`.
  - Signal/frame types: `gsm_signal` (16-bit signed expected), `gsm_byte`, `gsm_frame[33]`.
  - Version/constants: `GSM_MAGIC`, `GSM_MAJOR/MINOR/PATCHLEVEL`.
  - Runtime options: `GSM_OPT_VERBOSE`, `GSM_OPT_FAST`, `GSM_OPT_LTP_CUT`, `GSM_OPT_WAV49`, `GSM_OPT_FRAME_INDEX`, `GSM_OPT_FRAME_CHAIN`.
  - Prototype-compat macros: `NeedFunctionPrototypes`, `GSM_P(...)`.
- **Dependencies:** Conditional `<stdio.h>` for `FILE*`; relies on internal `struct gsm_state` definition elsewhere.
- **Integration role:** Stable external boundary used by callers (e.g., Wine-side consumers) without exposing internal codec state/layout.
- **Risks:** Legacy prototype toggles (`__STDC__`, `_NO_PROTO`) can create build variability; assumes `short` is 16-bit and frame size is fixed.
- **Study notes:** Track where `gsm_option` maps option IDs to `struct gsm_state` fields and how `gsm_explode/implode` are used versus `encode/decode`.

### `sources/gaming/wine/libs/gsm/inc/private.h`
- **Purpose:** Internal implementation contract for the GSM codec: state layout, fixed-point helpers, codec stage prototypes, and tables.
- **Important symbols/config:**
  - Core numeric typedefs: `word`, `longword`, `uword`, `ulongword`.
  - `struct gsm_state` contains all persistent DSP state (preprocess, LPC, LTP, synthesis, debug/fast/wav49 flags, frame chaining).
  - Saturation/math limits: `MIN_WORD/MAX_WORD`, `MIN_LONGWORD/MAX_LONGWORD`.
  - Shift behavior macro `SASR` handles arithmetic-right-shift portability.
  - Inlined arithmetic macros: `GSM_MULT_R`, `GSM_MULT`, `GSM_L_MULT`, `GSM_L_ADD`, `GSM_ADD`, `GSM_SUB`, `GSM_ABS`.
  - Internal pipeline entry points: `Gsm_Coder`, `Gsm_Decoder`, `Gsm_Preprocess`, `Gsm_LPC_Analysis`, LTP/RPE/synthesis functions.
  - Table externs guarded by `#ifndef GSM_TABLE_C`.
- **Dependencies:** Includes `proto.h` for prototype macros and `unproto.h` cleanup; depends on compilation units providing arithmetic funcs, codec stages, and lookup tables.
- **Integration role:** Shared internal ABI across many C files in `libs/gsm`; defines exact state memory contract and function graph between codec stages.
- **Risks:** Heavy macro arithmetic is nontrivial and side-effect-prone; portability depends on integer widths and signed-shift semantics; comments note “nonportable, but faster” paths.
- **Study notes:** Map each `gsm_state` field to producer/consumer functions; verify where temp vars required by macros (e.g., `ltmp`, `utmp`) are declared in implementation files.

### `sources/gaming/wine/libs/gsm/inc/proto.h`
- **Purpose:** Compatibility layer for ANSI C vs K&R C function prototype styles.
- **Important symbols/config:**
  - Detects `NeedFunctionPrototypes` via `__cplusplus`/`__STDC__`, disables via `_NO_PROTO`.
  - Defines `P(...)` and `P0..P8` macros to emit either ANSI prototypes or K&R-style declarations.
  - Undefines potentially conflicting macro names first (`P`, `P0..P8`).
- **Dependencies:** Consumed by internal headers/source needing portable declaration syntax.
- **Integration role:** Central abstraction that lets old source compile across very old toolchains.
- **Risks:** Modern compilers rarely need this; macro namespace pollution/ordering issues remain possible if headers are included out of expected order.
- **Study notes:** Check whether current build still depends on non-prototype mode; if not, this layer may be historical-only but still required for exact upstream sync.

### `sources/gaming/wine/libs/gsm/inc/unproto.h`
- **Purpose:** Undefines prototype macros introduced by `proto.h` to avoid leaking them beyond internal header scope.
- **Important symbols/config:** Conditional on `PROTO_H`, then `#undef` of `P`, `P0..P8`, and `PROTO_H`.
- **Dependencies:** Expected to be included after headers that used `proto.h`.
- **Integration role:** Header hygiene mechanism preventing macro collisions in downstream includes.
- **Risks:** Include-order fragility; undefining `PROTO_H` is unusual and can surprise maintainers if re-inclusion assumptions differ.
- **Study notes:** Confirm include chains always pair `proto.h` with `unproto.h`; audit for any file that expects `P` macros after including `private.h`.

