# Research: sources/multimedia/sof/src/math/fft/fft_multi_generic.c

Source group: `group-025913-0995313e05b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/math/fft/CMakeLists.txt`
- **Purpose:** Build-file selector for FFT implementations.
- **Important symbols/configuration:** `CONFIG_MATH_16BIT_FFT`, `CONFIG_MATH_32BIT_FFT`, `CONFIG_MATH_FFT_MULTI`; runtime target split via `is_zephyr(zephyr)`.
- **Dependencies:** `fft_common.c` always; optional `fft_16*.c`, `fft_32*.c`, `fft_multi*.c`.
- **Integration role:** Routes sources to `zephyr_library_sources(...)` for Zephyr builds or `add_local_sources(sof ...)` for non-Zephyr/test/plugin builds.
- **Risks:** Macro combinations can compile multiple backends; symbol collisions are avoided only if `FFT_GENERIC`/`FFT_HIFI3` guards are consistent elsewhere.
- **Study notes:** This is the feature gate entrypoint for FFT code presence in final binaries.

## `sources/multimedia/sof/src/math/fft/fft_16.c`
- **Purpose:** Generic C 16-bit FFT/IFFT executor (`fft_execute_16`) for power-of-two plans.
- **Important symbols/configuration:** Compiled only under `FFT_GENERIC`; uses `twiddle_real_16[]`/`twiddle_imag_16[]`; relies on `plan->size`, `plan->len`, `plan->bit_reverse_idx`.
- **Dependencies:** `sof/math/icomplex16.h` helpers (`conj`, `shift`, `mul`, `add`, `sub`), twiddle tables.
- **Integration role:** Core scalar fallback path when HiFi3 intrinsics are unavailable.
- **Risks:** Bit-reverse preload loop starts at `i=1` (index 0 not explicitly written here), so correctness depends on upstream buffer state/assumptions. IFFT handling differs from 32-bit path (no explicit output conjugation), worth validating against reference math.
- **Study notes:** Classic iterative Cooley-Tukey structure; input is pre-shrunk by `len` bits to control overflow.

## `sources/multimedia/sof/src/math/fft/fft_16_hifi3.c`
- **Purpose:** HiFi3-optimized 16-bit FFT/IFFT implementation of `fft_execute_16`.
- **Important symbols/configuration:** Compiled under `FFT_HIFI3`; uses Xtensa HiFi3 intrinsics and `twiddle_16.h`.
- **Dependencies:** `xtensa/tie/xt_hifi3.h`, `fft_plan` layout, same twiddle tables as generic.
- **Integration role:** Architecture-optimized replacement for generic 16-bit path.
- **Risks:** Same index-0 preload behavior as generic (`i=1` start). IFFT also uses input conjugation + final shift without explicit output conjugation; confirm intentional convention match.
- **Study notes:** Uses packed operations and saturating shifts; includes odd-size tail handling for vectorized shift-back loop.

## `sources/multimedia/sof/src/math/fft/fft_32.c`
- **Purpose:** Generic C 32-bit FFT/IFFT executor (`fft_execute_32`).
- **Important symbols/configuration:** `FFT_GENERIC`; `twiddle_real_32[]`/`twiddle_imag_32[]`; full bit-reverse copy from `i=0`.
- **Dependencies:** `icomplex32` arithmetic helpers and twiddle coefficient tables.
- **Integration role:** Baseline 32-bit FFT used directly and by multi-FFT composition.
- **Risks:** In-place input conjugation for IFFT mutates `plan->inb32`; callers must tolerate input modification.
- **Study notes:** IFFT path does conjugate-input -> FFT -> conjugate-output + left shift, matching standard reuse of forward FFT kernel.

## `sources/multimedia/sof/src/math/fft/fft_32_hifi3.c`
- **Purpose:** HiFi3-optimized 32-bit FFT/IFFT implementation.
- **Important symbols/configuration:** `FFT_HIFI3`; explicit stage split: depth-1 no-twiddle butterfly, depth>=2 mixed butterfly loop.
- **Dependencies:** HiFi3 intrinsics, 32-bit twiddle tables, `fft_plan` bit-reverse index table.
- **Integration role:** High-performance backend for Xtensa targets.
- **Risks:** More pointer/arithmetic complexity than generic path (maintenance risk). Includes `rtos/alloc.h` but no visible allocator use in this file.
- **Study notes:** Uses fused MAC patterns (`AE_MUL*` + round) and fast `j=0` butterflies to reduce multiply overhead.

## `sources/multimedia/sof/src/math/fft/fft_common.c`
- **Purpose:** Shared plan lifecycle and bit-reverse table initialization (`fft_plan_common_new`, `mod_fft_plan_new`, `mod_fft_plan_free`).
- **Important symbols/configuration:** `FFT_SIZE_MIN/MAX` validation (in `mod_fft_plan_new`), power-of-two guard, `bits` switch for 16/32 plan wiring.
- **Dependencies:** module allocator APIs (`mod_zalloc`, `mod_free`), logging/trace, `is_power_of_2`.
- **Integration role:** Central allocator/configurator consumed by single-FFT and multi-FFT setup paths.
- **Risks:** In `fft_plan_common_new`, invalid `bits` returns `NULL` without freeing already allocated `plan` (leak). Bit-reverse init assumes zeroed index 0 (true for `mod_zalloc` usage).
- **Study notes:** Clean separation between common plan creation and optional bit-reverse table ownership.

## `sources/multimedia/sof/src/math/fft/fft_common.h`
- **Purpose:** Header declarations for shared FFT plan helpers.
- **Important symbols/configuration:** Declares `fft_plan_common_new(...)` and `fft_plan_init_bit_reverse(...)`.
- **Dependencies:** Requires visibility of `struct processing_module`, `struct fft_plan`, and integer typedefs from including translation units.
- **Integration role:** Internal API contract used by multiple FFT source files.
- **Risks:** Doc comment says only 32-bit currently supported, but implementation accepts 16 and 32; documentation drift may mislead maintainers.
- **Study notes:** Keep this header aligned with behavior in `fft_common.c` to prevent incorrect caller assumptions.

## `sources/multimedia/sof/src/math/fft/fft_multi.c`
- **Purpose:** Multi-FFT plan constructor/destructor for composite sizes (`mod_fft_multi_plan_new/free`), especially `3 * 2^N`.
- **Important symbols/configuration:** Supports `num_ffts=1` (power-of-two) or `num_ffts=3` (size divisible by 3); `bits` currently only `32`.
- **Dependencies:** Shared plan helper `fft_plan_common_new`, bit-reverse init, block allocator (`mod_balloc`) for temporary complex buffers, `twiddle_3072_32.h` provider linkage.
- **Integration role:** Prepares subplans and temporary buffer topology used by `fft_multi_execute_32`.
- **Risks:** Error path after partial subplan creation can leak already-created `plan->fft_plan[i]` entries (only temp buffers/plan freed). Feature scope is constrained to 32-bit and radix-3 composite.
- **Study notes:** Subplans share one bit-reverse table by pointer assignment, avoiding duplicate tables.

## `sources/multimedia/sof/src/math/fft/fft_multi_generic.c`
- **Purpose:** Generic mixed-radix execution (`fft_multi_execute_32`) and 3-point DFT kernel (`dft3_32`).
- **Important symbols/configuration:** `FFT_GENERIC`; external twiddle arrays `multi_twiddle_real_32[]` / `multi_twiddle_imag_32[]`; constants `DFT3_*`.
- **Dependencies:** Base `fft_execute_32`, `icomplex32` ops, `memset`; optional `stdio` when `DEBUG_DUMP_TO_FILE`.
- **Integration role:** Implements composite FFT by demux -> per-subFFT -> twiddle merge -> DFT3 recombination; falls back to single FFT path when `num_ffts==1`.
- **Risks:** IFFT path conjugates input buffer in place (caller-visible mutation). Scaling uses per-subFFT compensation plus final `*3`; correctness depends on fixed-radix assumptions.
- **Study notes:** Twiddle index stride `m = FFT_MULTI_TWIDDLE_SIZE / 2 / fft_size` couples supported sizes to table design.

## `sources/multimedia/sof/src/math/fft/fft_multi_hifi3.c`
- **Purpose:** HiFi3-optimized equivalents of `dft3_32` and `fft_multi_execute_32`.
- **Important symbols/configuration:** `FFT_HIFI3`; same `DFT3_*` constants and external multi twiddle arrays as generic path.
- **Dependencies:** Xtensa HiFi3 intrinsics, base `fft_execute_32`, shared `fft_multi_plan` layout.
- **Integration role:** Performance path for composite FFT on HiFi3/HiFi4-class DSP targets, functionally mirroring generic logic.
- **Risks:** In-place IFFT conjugation of input persists here too; tight intrinsic code is harder to audit for arithmetic corner cases than scalar version.
- **Study notes:** Uses fused 64-bit MAC complex multiply and packed `{real,imag}` operations; final IFFT compensation combines conjugate, shift-left, and saturating multiply-by-3.

