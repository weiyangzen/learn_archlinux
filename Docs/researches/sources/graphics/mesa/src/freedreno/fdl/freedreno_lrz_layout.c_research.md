# Research: sources/graphics/mesa/src/freedreno/fdl/freedreno_lrz_layout.c

Source group: `group-020926-e4faaa0c4fa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd5_layout.c`
- **Purpose:** Computes a5xx image memory layout (`fdl5_layout_image`) for non-UBWC resources.
- **Important symbols/config:** `layout->cpp` includes MSAA factor; `layer_first = !is_3d`; pitch alignment uses `fdl_set_pitchalign()` with tighter alignment for small `cpp`; last mip may over-allocate height for GMEM blit safety.
- **Dependencies:** `freedreno_layout.h`, `util_format_*`, `u_minify`, `align`, `ffs`.
- **Integration role:** Core allocator path for gen5 resources used by layout tests and higher-level driver image setup.
- **Risks:** Assumes no UBWC (`assert(!ubwc && !force_ubwc)`); 3D `size0` stabilization logic is heuristic (`0xf000` cutoff), so edge-case regressions can occur in high mips.
- **Study notes:** Compare with `fdl6_layout_image` to understand generational differences in 3D handling and tile/linear fallback.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd5_layout_test.c`
- **Purpose:** Unit test executable for fd5 layout, with blob-derived expected slices.
- **Important symbols/config:** `testcases[]` include basic 2D and suspicious 3D CTS-derived cases; GPU target is `gpu_id = 540`.
- **Dependencies:** `fd_layout_test.h`, `freedreno_layout.h`, `common/fd5_hw.h`.
- **Integration role:** Regression guard for fd5 layout math against known-good offsets/pitches.
- **Risks:** Small testcase set; may not catch broad format/array/sparse corner cases.
- **Study notes:** These cases are useful anchors when changing fd5 3D layer-size logic.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd6_format_table.c`
- **Purpose:** Maps Gallium `pipe_format` to a6xx vertex/texture/render-target formats + channel swap.
- **Important symbols/config:** `formats[PIPE_FORMAT_COUNT]` table via `FMT/VTC/...` macros; special-case helpers (`fd6_texture_format`, `fd6_texture_swap`, `fd6_color_format`); capability gating in `fd6_texture_format_supported` and `fd6_color_format_supported`.
- **Dependencies:** `u_format.h`, `fd6_format_table.h`, `freedreno_dev_info.h`, a6xx/a3xx enum definitions.
- **Integration role:** Central format translation layer used by descriptor/view setup and render path programming.
- **Risks:** Large static table is error-prone; subtle tile-mode/mutable special cases can break border color or CCU/TP consistency.
- **Study notes:** Track special-case paths for `A1R5G5B5`, `X24S8`, `Y8/NV12`, ASTC HDR, BPTC-on-a702, and chip<7 `R9G9B9E5`.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd6_format_table.h`
- **Purpose:** Public API for fd6 format conversion/swap/depth helpers.
- **Important symbols/config:** Inline swizzle converters `fdl6_swiz` and `fdl8_swiz`; function declarations marked `ATTRIBUTE_CONST`.
- **Dependencies:** `u_format.h`, `u_math.h`, `freedreno_common.h`, `fd6_hw.h`.
- **Integration role:** Shared interface for C/C++ code that emits descriptors and pipe-format-dependent state.
- **Risks:** ABI-level assumptions in static asserts for swizzle enum equivalence; breakage if enum mappings drift.
- **Study notes:** `fdl8_swiz` is explicit mapping (safer across gens), while `fdl6_swiz` relies on enum identity.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd6_layout.c`
- **Purpose:** Main a6xx+ image layout engine, including UBWC, sparse miptail handling, 3D rules, and explicit imported layouts.
- **Important symbols/config:** `fdl6_get_ubwc_blockwidth`, `fdl6_tile_alignment`, `fdl6_layout_image`; UBWC POT alignment for mipmapped textures; linear fallback threshold; `tile_all` policy toggles; sparse 64K miptail padding.
- **Dependencies:** `freedreno_layout.h`, `fd6_hw.h`, format helpers, `fd_dev_info` props.
- **Integration role:** Core resource layout path used by Vulkan/Gallium across texture types and GPU feature variants.
- **Risks:** Many feature interactions (UBWC vs mutable vs sparse vs 3D vs explicit pitch); assertions enforce assumptions that external importers must satisfy.
- **Study notes:** Read in this order: setup flags, pitch/base alignment branch, mip loop (size math), sparse tail adjustments, UBWC relocation to buffer front.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd6_layout_test.c`
- **Purpose:** Extensive fd6 layout regression corpus for a630 and a660 behavior.
- **Important symbols/config:** Two testcase arrays (`testcases_a630`, `testcases_a660`); covers linear/tiled/UBWC, pitch edge thresholds (129/257/513 patterns), 3D `size0`, UBWC mip fallback differences by generation.
- **Dependencies:** `freedreno_layout.h`, `fd_layout_test.h`, `fd6_hw.h`.
- **Integration role:** Validates compatibility with blob-observed layouts and past bugfixes.
- **Risks:** Some known disagreements are disabled (`#if 0`), leaving gaps; expected offsets tightly coupled to implementation quirks.
- **Study notes:** The comments document historical failure modes, useful when refactoring pitch/minification logic.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd6_tiled_memcpy.cc`
- **Purpose:** CPU-side conversions between linear and fd6 tiled (uncompressed UBWC-block layout) memory, optimized per architecture.
- **Important symbols/config:** Swizzle math (`get_pixel_offset`, `block_x_xormask`, `block_y_xormask`), bank swizzle (`fdl6_get_bank_mask/shift`), copy kernels (`memcpy_small`, `memcpy_large`), specialized block copies for cpp 1/2/4/8/16 with AArch64/AVX2 paths.
- **Dependencies:** `freedreno_layout.h`, SIMD headers (`arm_neon.h`, `immintrin.h`), UBWC config (`fdl_ubwc_config`).
- **Integration role:** Enables staging/readback/upload paths that must understand tiled layout without full compression handling.
- **Risks:** Handwritten asm and SIMD intrinsics are fragile; correctness depends on exact swizzle/bank formulas and cpp assumptions; unsupported cpp hits `UNREACHABLE`.
- **Study notes:** `USE_SLOW_PATH` offers a reference-style algorithm for debugging optimized-path mismatches.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd6_view.cc`
- **Purpose:** Builds texture/storage descriptors and related register payloads for a6xx/a7xx/a8xx from `fdl_layout` + view args.
- **Important symbols/config:** `fdl6_format_swiz`, templated `fdl6_texswiz<CHIP>`, `fdl6_view_init<CHIP>`, `fdl6_buffer_view_init<CHIP>`; special handling for D24/S8, YUV multi-plane, UBWC flags, mutable resources, filter descriptors.
- **Dependencies:** `freedreno_layout.h`, `fd6_format_table.h`, hardware bitfield macros/enums, util format helpers.
- **Integration role:** Key bridge from abstract layout/format metadata to hardware command-stream descriptors.
- **Risks:** Very high complexity and chip-conditional packing; subtle swizzle/border-color interactions; compressed/uncompressed reinterpretation logic can be regression-prone.
- **Study notes:** Separate mental model by target generation (A6/A7 vs A8) and by usage (sampled vs storage vs color attachment/blit).

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd_layout_test.c`
- **Purpose:** Shared validation helper that compares computed layout vs testcase expectations.
- **Important symbols/config:** `fdl_test_layout` auto-infers mip count from expected pitches, dispatches fd5 vs fd6 by `fd_dev_gen`, compares offsets/pitch/optional `size0`/UBWC slices, dumps layout on failure.
- **Dependencies:** `freedreno_layout.h`, `fd_layout_test.h`, `fd6_hw.h`.
- **Integration role:** Reused by fd5/fd6 test executables to keep assertion logic centralized.
- **Risks:** Mip-level inference depends on testcase pitch population; incorrect testcase structure can mask or misreport failures.
- **Study notes:** UBWC offset normalization (subtracting first color offset) is intentional for most recorded cases.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/fd_layout_test.h`
- **Purpose:** Defines testcase schema for layout regression tests.
- **Important symbols/config:** `struct testcase` includes format, array/3D flags, expected per-mip `offset/pitch/size0`, and UBWC slices.
- **Dependencies:** `common/freedreno_dev_info.h` (device IDs).
- **Integration role:** Contract between testcase tables and `fdl_test_layout`.
- **Risks:** Bitfields (`tile_mode : 2`, flags) and partial initialization can hide intent if not carefully populated.
- **Study notes:** `size0` is optional and mainly used to pin 3D layer-size behavior.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/freedreno_layout.c`
- **Purpose:** Generic layout utilities: buffer layout init, debug dump, tile-mode description, sparse block-shape table.
- **Important symbols/config:** `fdl_layout_buffer`, `fdl_dump_layout`, `fdl_get_sparse_block_size`.
- **Dependencies:** `freedreno_layout.h`, stdio/inttypes helpers.
- **Integration role:** Shared support layer used by layout engines and tests.
- **Risks:** Sparse block table assumes valid block sizes/MSAA set; invalid inputs hit `UNREACHABLE`.
- **Study notes:** `fdl_dump_layout` output is the primary forensic tool when tests fail.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/freedreno_layout.h`
- **Purpose:** Central API/types for freedreno resource layout, view args, UBWC config, and helper inlines.
- **Important symbols/config:** `fdl_layout`, `fdl_image_params`, `fdl_slice`, `fdl_view_args`, `fdl6_view`; critical inlines for pitch, offsets, tile/UBWC enable, sparse miptail, linear fallback threshold.
- **Dependencies:** util format/math/debug headers, freedreno common/device info.
- **Integration role:** Core contract shared by C and C++ code across layout calculation, descriptor creation, and copy helpers.
- **Risks:** Many behavior-defining rules encoded in inlines/macros; misuse (e.g., non-POT `cpp` with `fdl_cpp_shift`) can assert/crash.
- **Study notes:** This header is the best entry point to understand invariants before reading fd5/fd6 implementations.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/freedreno_lrz_layout.c`
- **Purpose:** Initializes legacy/gen5 LRZ buffer layout.
- **Important symbols/config:** `fdl5_lrz_layout_init` computes LRZ pitch/height in 8x8 granularity, scales for MSAA (2x/4x), appends 0x1000 fast-clear area.
- **Dependencies:** `freedreno_lrz_layout.h`, compiler fallthrough macro.
- **Integration role:** Provides non-templated LRZ sizing path for older hardware flow.
- **Risks:** Only handles specific MSAA cases explicitly; minimal validation.
- **Study notes:** Newer-gen logic is mainly in C++ templates in the header, not this C file.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/freedreno_lrz_layout.h`
- **Purpose:** LRZ layout structs and C/C++ helpers for gen5+ through gen8+, including fast-clear and FDM offset sizing logic.
- **Important symbols/config:** `fdl_lrz_layout`, `fdl6_lrz_get_fc_size<CHIP>`, `fdl6_lrz_get_max_fdm_extra_size<CHIP>`, `fdl6_lrz_layout_init<CHIP>`.
- **Dependencies:** `freedreno_layout.h`; C++ side uses `freedreno_lrz.h`, `fd_dev_info`, chip traits.
- **Integration role:** Computes LRZ memory footprint/offsets consistent with chip capabilities and fast-clear limits.
- **Risks:** Many chip- and property-dependent constraints (FC size caps, clear-height limits); wrong parameters can disable LRZ entirely (`lrz_total_size = 0`).
- **Study notes:** Pay attention to A8XX block tables and the “bail out if cannot clear in one go” condition.

### FILE: `sources/graphics/mesa/src/freedreno/fdl/meson.build`
- **Purpose:** Build wiring for `libfreedreno_layout` and fd5/fd6 layout tests.
- **Important symbols/config:** Static library sources include core layout/format/view/memcpy/LRZ files; tests generated in loop for majors `5` and `6`.
- **Dependencies:** links against `idep_mesautil`, `idep_libfreedreno_common`, plus NIR headers for library.
- **Integration role:** Defines compilation unit boundaries and ensures regression tests are part of `freedreno` suite.
- **Risks:** Missing source updates here can silently exclude new implementation files from build/test.
- **Study notes:** `build_by_default: false` means consumers/tests trigger build; useful when tracing CI behavior.

