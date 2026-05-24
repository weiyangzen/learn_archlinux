# Research: sources/multimedia/ffmpeg/libavcodec/aarch64/vp9mc_16bpp_neon.S

Source group: `group-023414-5ed68274f191`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9mc_16bpp_neon.S`

- **Purpose**
  - AArch64 NEON VP9 motion-compensation kernels for **high bit depth** paths (10-bit and 12-bit, stored as 16bpp samples).
  - Implements both `put` (write filtered result) and `avg` (average with existing dst) for horizontal and vertical 8-tap subpel filters, plus width-specific avg helpers (`ff_vp9_avg{4,8,16,32,64}_16_neon`).

- **Important symbols / configuration**
  - Public ABI follows comment signature: `(dst, dst_stride, ref, ref_stride, h, mx, my)`.
  - Macro families:
    - `extmlal`: extract shifted source windows and signed multiply-accumulate into 32-bit lanes.
    - `do_8tap_h`, `do_8tap_v`: core horizontal/vertical engines.
    - `do_8tap_h_func` / `do_8tap_v_func`: exported wrappers.
  - Clamp max is built from bpp using `mvni v31.8h` (or `v1` in vertical wrappers), then `umin` after `sqrshrun`.
  - Filter table dependency: `ff_vp9_subpel_filters`; wrapper computes coefficient pointer via `movrel` + `index << 4`.
  - Export generation covers filters `regular/sharp/smooth`, widths `64/32/16/8/4`, bpp `10/12`, directions `h/v`, types `put/avg`.

- **Dependencies**
  - `libavutil/aarch64/asm.S` macro framework (`function`, `endfunc`, `movrel`).
  - External data symbol `ff_vp9_subpel_filters`.
  - NEON integer SIMD (`smull/smlal/sqrshrun/urhadd/ext/umin`).

- **Integration role**
  - Forms the highbd VP9 MC backend used by DSP init/dispatch on AArch64 NEON-capable builds.
  - Wrappers translate runtime `mx/my` filter phase into filter-vector address and jump to specialized inner kernels.

- **Risks / constraints**
  - Several loops consume rows in chunks (`#2` or `#4`); callers must satisfy expected height granularity per kernel.
  - `do_8tap_4v` comment explicitly says it is intended for 4 or 8 output lines.
  - Correctness relies on exact filter-table layout (`16 bytes per phase`) and stride arithmetic.
  - One store in `ff_vp9_avg4_16_neon` uses `st1 {v1.8b}` while surrounding ops are 4h-lane; likely intentional packing aliasing, but worth double-check in audits.

- **Study notes**
  - This file uses **32-bit accumulators** for highbd filtering, then rounds right by 7 and clamps to bitdepth max.
  - Good anchor points: wrappers (`ff_vp9_put_*_{h,v}_{10,12}_neon`) then expand macros to inspect actual control flow.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9mc_aarch64.S`

- **Purpose**
  - Minimal scalar AArch64 copy kernels for large block widths: `ff_vp9_copy128_aarch64`, `ff_vp9_copy64_aarch64`, `ff_vp9_copy32_aarch64`.

- **Important symbols / configuration**
  - Uses paired 64-bit loads/stores (`ldp/stp`) to copy one row at a time, then advances by `ref_stride` (`x3`) and `dst_stride` (`x1`).
  - Height loop is `w4` rows with `subs ... b.ne`.

- **Dependencies**
  - `libavutil/aarch64/asm.S` function macros only; no NEON usage.
  - No filter tables; pure memcpy-like row copies.

- **Integration role**
  - Fast path when VP9 MC resolves to direct copy for these block widths.
  - Complements NEON kernels by covering straightforward non-filtered transfers.

- **Risks / constraints**
  - Width-specific entry points assume exact fixed row byte counts (32/64/128).
  - Performance/correctness depend on sane stride and non-overlapping buffers per caller contract.

- **Study notes**
  - This file is intentionally simple; useful as baseline when comparing filtered-kernel dispatch behavior.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vp9mc_neon.S`

- **Purpose**
  - AArch64 NEON VP9 MC kernels for **8-bit** pixels: copy, avg, and 8-tap subpel filtering (horizontal + vertical, `put`/`avg`, widths 4..64, filters regular/sharp/smooth).

- **Important symbols / configuration**
  - Basic helpers: `ff_vp9_copy{4,8,16}_neon`, `ff_vp9_avg{4,8,16,32,64}_neon`.
  - Horizontal core macro `do_8tap_h type,size,idx1,idx2` and vertical cores `do_8tap_8v` / `do_8tap_4v` are emitted in two variants:
    - `..._34` and `..._43` (largest positive coefficient index ordering).
  - Wrapper selection:
    - Horizontal wrappers branch on `cmp w5, #8` (phase `mx`) to choose `_34` vs `_43`.
    - Vertical wrappers branch on `cmp w6, #8` (phase `my`) similarly.
  - Filter vector fetched from `ff_vp9_subpel_filters` with phase offset (`<<4` bytes per entry).
  - Uses `extmla` + `extmulqadd` / `convolve` macros to manage accumulation and saturation around dominant coefficients.

- **Dependencies**
  - `libavutil/aarch64/asm.S`.
  - External `ff_vp9_subpel_filters`.
  - NEON lane ops (`uxtl`, `mla`, `sqadd`, `sqrshrun`, `urhadd`, `trn1`, etc.).

- **Integration role**
  - Main AArch64 SIMD backend for standard 8-bit VP9 interpolation and compound averaging.
  - Exports the symbol matrix expected by VP9 DSP registration (`ff_vp9_{put,avg}_{regular,sharp,smooth}{w}_{h,v}_neon`).

- **Risks / constraints**
  - Several kernels process 2 or 4 rows per loop; height assumptions must match dispatcher usage.
  - 4-wide vertical path is specialized and register-packed; higher maintenance risk due to dense `trn1`/packing logic.
  - Saturating arithmetic strategy assumes VP9 filter coefficient properties; changes to filter design would require revalidation.

- **Study notes**
  - Key optimization idea: split accumulation so the biggest positive tap is added with saturation (`sqadd`) to avoid overflow in 16-bit accumulators.
  - For understanding behavior quickly, inspect wrapper phase-branching first, then corresponding `_34`/`_43` inner macro expansions.

