# Research: sources/multimedia/ffmpeg/libavcodec/aarch64/vp9dsp_init_16bpp_aarch64_template.c

Source group: `group-023413-cccaa124d2c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9dsp_init_16bpp_aarch64_template.c`
- **Purpose**: Template initializer for VP9 AArch64 high-bit-depth DSP (10/12bpp), wiring motion compensation, inverse transforms, and loop-filter function pointers in `VP9DSPContext`.
- **Key symbols/config**: `BPP` and `INIT_FUNC` drive specialization; macro families (`declare_fpel`, `decl_mc_funcs`, `define_8tap_2d_fn`, `define_itxfm*`, `define_loop_filter*`) generate many symbol declarations and helper wrappers.
- **CPU gating**: Uses `av_get_cpu_flags()`, `have_armv8()`, `have_neon()` to select `_aarch64` copy paths and NEON kernels.
- **Dependencies**: `vp9dsp_init.h`, `libavutil/aarch64/cpu.h`, and externally defined NEON symbols (mostly from `.S` files).
- **Integration role**: Produces `ff_vp9dsp_init_10bpp_aarch64` / `ff_vp9dsp_init_12bpp_aarch64`-style initializers via template inclusion.
- **Risks/study notes**: Heavy macro indirection; indexing into `dsp->mc[...]` is dense and easy to mis-map. The 2D 8-tap temp-buffer sizing and `h+8` logic are correctness-sensitive.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9dsp_init_aarch64.c`
- **Purpose**: Main AArch64 VP9 DSP initializer for 8bpp plus dispatch to 10/12bpp init paths.
- **Key symbols/config**: `ff_vp9dsp_init_aarch64(VP9DSPContext *dsp, int bpp)`; local init helpers for MC (`vp9dsp_mc_init_aarch64`), inverse transforms, and loop filters.
- **Bit-depth routing**: `bpp==10` -> `ff_vp9dsp_init_10bpp_aarch64`; `bpp==12` -> `ff_vp9dsp_init_12bpp_aarch64`; `bpp!=8` returns.
- **Dependencies**: `libavcodec/vp9dsp.h` context layout/enums, `vp9dsp_init.h`, and NEON/AArch64 symbols declared here but implemented elsewhere.
- **Integration role**: Single entrypoint that binds runtime-decoder callbacks to architecture-specific kernels.
- **Risks/study notes**: Name/signature consistency with assembly exports is critical; any mismatch silently breaks acceleration fallback behavior.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9itxfm_16bpp_neon.S`
- **Purpose**: High-bit-depth (10/12bpp) NEON inverse-transform+add kernels for VP9 block sizes 4x4/8x8/16x16/32x32.
- **Key symbols/config**: Coefficient tables (`itxfm4_coeffs`, `idct_coeffs`, `iadst*`), butterfly/transpose macro framework, exported `ff_vp9_*_add_10_neon` / `_12_neon`.
- **Algorithm structure**: Two-pass separable transforms with transpose between passes; specialized DC-only and reduced-coefficient paths keyed by `eob`; partial pipelines (`quarter`, `half`) reduce work.
- **Dependencies**: `asm.S`, `neon.S` macro utilities; function pointers assigned by the init template.
- **Integration role**: Implements the compute-heavy residual reconstruction backend used through `dsp->itxfm_add`.
- **Risks/study notes**: Complex control flow (alternate labels, preserved regs), stack temp buffers (`1024`/`4096` bytes), and saturation/clamp paths (`w5`/`w13` max-pixel) are high-risk areas for subtle bugs.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9itxfm_neon.S`
- **Purpose**: 8bpp NEON inverse-transform+add implementation for the same VP9 transform families (4x4/8x8/16x16/32x32).
- **Key symbols/config**: Same conceptual macro pipeline as 16bpp file but with byte-domain packing (`sqxtun` to `.8b/.16b`) and 8-bit saturation semantics.
- **Algorithm structure**: Shared IDCT/IADST butterfly primitives, DC-only fast paths, partial `eob`-aware branches, transpose-driven two-pass transforms.
- **Dependencies**: `neon.S` transpose helpers, `vp9dsp_init_aarch64.c` bindings.
- **Integration role**: Core 8-bit residual reconstruction engine used by default VP9 decode path on AArch64 NEON.
- **Risks/study notes**: Macro-generated code is hard to audit linearly; confirm register lifetimes and temp-buffer addressing when changing any pass1/pass2 helper.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9lpf_16bpp_neon.S`
- **Purpose**: High-bit-depth (10/12bpp) VP9 loop-filter kernels (vertical/horizontal, widths 4/8/16, plus mixed-edge variants like `44/48/84/88`).
- **Key symbols/config**: Central `loop_filter` macro over 16-bit lanes; BPP frontends scale thresholds (`E/I/H`) and set max sample (`(1<<bpp)-1`).
- **Dependencies**: `neon.S` transpose macros for horizontal filtering; exported symbol names matched by `vp9dsp_init_16bpp_aarch64_template.c`.
- **Integration role**: Deblocking backend for high-bit-depth decode, including combined-edge helpers for mixed filter widths.
- **Risks/study notes**: Alternate-return-label flow (`x13/x14/x15`) and selective writeback paths are easy to break; threshold scaling per bpp must stay consistent with spec math.

### `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9lpf_neon.S`
- **Purpose**: 8bpp VP9 loop-filter NEON implementation, plus 16-byte mixed-lane variants for combined edge modes.
- **Key symbols/config**: Width/vector templating via many `*_sz` macros, core `loop_filter` macro parameterized by element width (`.8b`/`.16b`) and mix mode.
- **Dependencies**: `neon.S` transpose primitives and ABI helpers; init code assigns these exports into `dsp->loop_filter_*`.
- **Integration role**: Primary deblocking path for 8-bit VP9 on AArch64; mix variants support paired edge configurations used by VP9 filter tables.
- **Risks/study notes**: Very high macro complexity and mixed-size paths increase maintenance risk; early-exit branches and partial writebacks are correctness hotspots.

