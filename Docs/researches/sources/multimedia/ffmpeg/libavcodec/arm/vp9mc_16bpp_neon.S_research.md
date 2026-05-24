# Research: sources/multimedia/ffmpeg/libavcodec/arm/vp9mc_16bpp_neon.S

Source group: `group-023423-c6e12b49298b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9lpf_neon.S`

- **Purpose:** ARM NEON implementation of VP9 loop filtering (deblocking) for multiple edge widths and directions (`v/h`, `4/8/16`, including 16-wide two-pass wrappers).
- **Important symbols/config:**
  - Transpose helpers: `transpose_q_8x8`, `transpose_q_4x4` (for horizontal filtering via transpose/filter/transpose-back).
  - Core filter macros: `loop_filter_q` (q-register path) and `loop_filter` parameterized by `wd` (`4/8/16`), with `loop_filter_4/_8/_16` wrappers.
  - Exported entry points like `ff_vp9_loop_filter_v_4_8_neon`, `ff_vp9_loop_filter_h_16_16_neon`.
  - Threshold usage maps to VP9 filter params (`mb_lim`, `lim`, `hev_thr`) via `r2/r3` + stack loads.
- **Dependencies:** `libavutil/arm/asm.S`, `neon.S` (function macros + transpose primitives like `transpose_8x8`, `transpose_4x4`, `transpose16_4x4`).
- **Integration role:** Performance-critical VP9 DSP backend selected on ARM/NEON; directly mutates edge pixels in-place and provides width/dir-specific kernels expected by VP9 decoder loop-filter dispatch.
- **Risks/maintenance notes:**
  - Control-flow labels (`6f/7f/8f/9f`) are macro-local but fragile when refactoring.
  - Stack-offset reads (for `hev_thr`) depend on exact push/pop layout.
  - Register-pressure is high; small changes can silently clobber state.
  - Horizontal paths rely on exact transpose/writeback region semantics (only inner pixels changed in some paths).
- **Study notes:** Read in order: `loop_filter` macro logic (`fm`, `hev`, `flat8in/out`) -> `loop_filter_16` branches -> one vertical and one horizontal public wrapper to understand load/store geometry.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9mc_16bpp_neon.S`

- **Purpose:** High bit-depth (16-bit sample storage; VP9 10/12-bit content) NEON motion-compensation kernels: copy, avg, and 8-tap subpel filters (horizontal/vertical, `put`/`avg`).
- **Important symbols/config:**
  - Basic ops: `ff_vp9_copy128_neon`, `ff_vp9_avg64_16_neon`, etc.
  - Filter generators: `do_8tap_h*`, `do_8tap_v*`, expanded across widths `4/8/16/32/64`, filter families `regular/sharp/smooth`, and bpp `10/12`.
  - Coeff source: `ff_vp9_subpel_filters` via `movrelx` + offset math.
  - Clamp max value computed from bpp using `vmvn.u16 ... #((0xffff << bpp) & 0xffff)`.
- **Dependencies:** `libavutil/arm/asm.S`; external filter table symbol `ff_vp9_subpel_filters`.
- **Integration role:** Highbd VP9 MC backend used by decoder prediction paths; handles both direct write (`put`) and compound blending (`avg`) with proper rounding/clip.
- **Risks/maintenance notes:**
  - Stride arithmetic is in bytes while data are 16-bit lanes; easy to break when modifying pointer math.
  - Macro expansion is large; a bug in one helper propagates to many generated functions.
  - Correctness depends on filter-table format/layout and coefficient scale (`>>7` rounding path).
- **Study notes:** Track one representative generated symbol (e.g. `ff_vp9_put_regular16_h_10_neon`) back through macro layers to understand calling convention and dataflow.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9mc_neon.S`

- **Purpose:** 8-bit VP9 motion-compensation NEON backend: copy/avg primitives plus 8-tap horizontal/vertical subpel filters for common block widths.
- **Important symbols/config:**
  - Copy/avg entry points: `ff_vp9_copy{4,8,16,32,64}_neon`, `ff_vp9_avg*`.
  - Horizontal/vertical macro families: `do_8tap_h*`, `do_8tap_v*`.
  - Dual kernel variants `_34` and `_43` selected by `cmp r5, #8` (coefficient-shape-dependent fast path for largest tap position).
  - Uses saturating accumulation strategy (`extmulqadd`, `vqadd.s16`) to control overflow around strongest coefficient.
- **Dependencies:** `libavutil/arm/asm.S`; external `ff_vp9_subpel_filters`.
- **Integration role:** Core low-bitdepth VP9 MC implementation used during inter prediction; generates many exported functions (`put/avg` × `regular/sharp/smooth` × width × `h/v`).
- **Risks/maintenance notes:**
  - Dense macro metaprogramming obscures per-function behavior; debugging requires mapping generated symbol -> macro params.
  - Overflow assumptions are documented in comments; altering coefficient handling/order may invalidate them.
  - Stack offsets for args vary by saved register set (`vpush` vs non-`vpush`) and are easy to mis-edit.
- **Study notes:** Compare with `vp9mc_16bpp_neon.S` to separate “algorithmic same, datatype different” parts from 8-bit-specific saturation tricks.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vpx_arith.h`

- **Purpose:** ARMv6 inline-asm implementations of VPX range-coder probability decode (`vpx_rac_get_prob`, branchy variant) for entropy decoding hot paths.
- **Important symbols/config:**
  - Compile-time gating: `#if HAVE_ARMV6_INLINE`.
  - ISA/assembler compatibility macros: `A/T` (ARM vs Thumb emission), `L/U` (conditional load style, including clang handling).
  - Functions: `vp56_rac_get_prob_armv6`, `vp56_rac_get_prob_branchy_armv6`.
  - Uses coder state fields (`high`, `code_word`, `bits`, `buffer`, `end`) and `ff_vpx_norm_shift`.
- **Dependencies:** VPX range-coder types/tables from surrounding codec code (`VPXRangeCoder`, `ff_vpx_norm_shift`), build config macros (`CONFIG_THUMB`, `__clang__`, `HAVE_ARMV6_INLINE`).
- **Integration role:** Low-level entropy bit decode primitive for VPx-family decoders on ARMv6-capable builds; replaces generic C fast path when enabled.
- **Risks/maintenance notes:**
  - Inline asm constraints and conditional instruction blocks are architecture/compiler sensitive.
  - Buffer-end check/load sequencing is subtle; mistakes can cause bitstream desync or OOB reads.
  - Hard to unit-isolate; usually validated only via full decode conformance/fuzzing.
- **Study notes:** Read alongside generic C implementation of the same primitive to verify equivalence of renormalization, split calculation, and bit decision paths.

