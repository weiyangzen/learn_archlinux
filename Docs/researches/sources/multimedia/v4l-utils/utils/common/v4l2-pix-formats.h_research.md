# Research: sources/multimedia/v4l-utils/utils/common/v4l2-pix-formats.h

Source group: `group-026299-0a37f2afcba5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/v4l-utils/utils/common/v4l2-info.cpp`
- **Purpose**: Central stringification/pretty-print utility for V4L2 metadata (capabilities, formats, enums, flags, standards) used by user-space tools.
- **Important symbols/config**: `flags2s`, `pixfmt2s` (via `#include "v4l2-pix-formats.h"`), `v4l2_info_capability`, `v4l2_info_subdev_capability`, `bufferflags2s`, `std2s`, `is_codec_format`.
- **Dependencies**: `v4l2-info.h`, kernel UAPI constants from `videodev2.h` / `v4l2-subdev.h`, generated switch fragment `v4l2-pix-formats.h`.
- **Integration role**: Shared formatting backend for multiple v4l-utils commands; normalizes textual output across ioctl dumps and diagnostics.
- **Risks**: Mapping drift as new kernel flags/formats land; unknown values are printed numerically (safe but less descriptive). Some logic is policy-like (`is_codec_format` excludes `QC08C/QC10C` despite compressed flag), so behavior may surprise callers.
- **Study notes**: `flags2s` is the reusable pattern; many helpers are thin wrappers over static `flag_def` tables. Good anchor file for understanding V4L2 enum/flag surface.

### FILE: `sources/multimedia/v4l-utils/utils/common/v4l2-info.h`
- **Purpose**: Public interface for the V4L2 info/string conversion helpers.
- **Important symbols/config**: `flag_def`, `NUM_ROUTES_MAX`, all `*2s` APIs, `is_codec_format`, `v4l2_tracer_info` macro.
- **Dependencies**: C++ `std::string`, Linux V4L2 UAPI headers.
- **Integration role**: Contract layer used by tools needing consistent user-facing formatting and capability logging.
- **Risks**: `v4l2_tracer_info` depends on low-level POSIX calls/macros; portability/build assumptions are implicit. Header and `.cpp` must remain in strict sync for enum coverage.
- **Study notes**: Inline overload `buftype2s(enum v4l2_buf_type)` avoids call-site casts; useful style for UAPI-heavy code.

### FILE: `sources/multimedia/v4l-utils/utils/common/v4l2-pix-formats.h`
- **Purpose**: Large switch-case fragment mapping V4L2 pixel/meta/compressed format IDs to readable descriptions.
- **Important symbols/config**: Hundreds of `case V4L2_*: return "...";` entries, included directly inside `pixfmt2s`.
- **Dependencies**: V4L2 format macros from kernel headers; inclusion context must be a switch over `format`.
- **Integration role**: Data table separated from logic to keep `v4l2-info.cpp` manageable.
- **Risks**: Easy to become stale versus kernel UAPI additions; include-fragment pattern is fragile if reused incorrectly.
- **Study notes**: Treat as generated/maintained lookup data; auditing coverage against kernel headers is high-value maintenance work.

### FILE: `sources/multimedia/v4l-utils/utils/common/v4l2-tpg-colors.c`
- **Purpose**: Color definition + conversion backend for Test Pattern Generator (TPG), with precomputed LUTs for fast runtime CSC.
- **Important symbols/config**: `tpg_colors`, `tpg_rec709_to_linear`, `tpg_linear_to_rec709`, `tpg_csc_colors`; `#ifdef COMPILE_APP` generator path with matrix/transfer math.
- **Dependencies**: `videodev2.h`, `v4l2-tpg-colors.h`, math library when building generator (`-lm`).
- **Integration role**: Supplies deterministic color data to `v4l2-tpg-core.c`; avoids per-pixel floating-point conversion at runtime.
- **Risks**: Precomputed table correctness is critical and hard to validate by inspection; if generation code changes without regenerating static tables, behavior diverges silently.
- **Study notes**: Two-mode file (runtime data vs generator tool). The comments document exact regeneration command and precision model (0x000–0xff0 scaling).

### FILE: `sources/multimedia/v4l-utils/utils/common/v4l2-tpg-colors.h`
- **Purpose**: Exposes TPG color/LUT externs to consumers.
- **Important symbols/config**: extern declarations for `tpg_colors`, rec709/linear LUTs, and `tpg_csc_colors` 3D table.
- **Dependencies**: `v4l2-tpg.h` for struct/type/enum bounds.
- **Integration role**: Thin bridge between `v4l2-tpg-core.c` and color-table compilation unit.
- **Risks**: Array dimension coupling to V4L2 enum maxima (`V4L2_COLORSPACE_DCI_P3`, `V4L2_XFER_FUNC_SMPTE2084`) must match producer file.
- **Study notes**: Minimal but central for link-time wiring of heavy static data.

### FILE: `sources/multimedia/v4l-utils/utils/common/v4l2-tpg-core.c`
- **Purpose**: Main software test-pattern renderer: format setup, color conversion, pattern generation, text overlay, movement, and buffer filling.
- **Important symbols/config**: `tpg_init`, `tpg_alloc/free`, `tpg_s_fourcc`, `precalculate_color`, `gen_twopix`, `tpg_precalculate_line`, `tpg_fill_plane_buffer`, `tpg_fillbuffer`, `tpg_gen_text`.
- **Dependencies**: `compiler.h`, `v4l2-tpg-colors.h`, V4L2 enums/macros, helper infra from `v4l2-tpg.h`.
- **Integration role**: Core engine used by utilities/tests to synthesize frames across many pixel formats and colorspace/quantization settings.
- **Risks**: High complexity and many format-specific branches; regressions likely when adding formats. Strong coupling among `fourcc` handling, packing, downsampling, and colorspace math. Performance/memory pressure scales with `max_line_width` allocations.
- **Study notes**: Architecture is “precompute then blit”: expensive color/line work cached, per-line fill is mostly memcpy/selection. `tpg_s_fourcc` is the key compatibility matrix.

### FILE: `sources/multimedia/v4l-utils/utils/common/v4l2-tpg.h`
- **Purpose**: Public API + portability shims for user-space TPG implementation.
- **Important symbols/config**: `struct tpg_data`, enums (pattern/quality/aspect/move/color encoding), inline setters/getters, scaling helpers (`tpg_hdiv`, `tpg_hscale_div`), allocation/random/clamp shims.
- **Dependencies**: `videodev2.h`, C stdlib/stdio/string/errno.
- **Integration role**: Single control surface for configuring and driving `v4l2-tpg-core.c`.
- **Risks**: Heavy inline/macro surface can hide side effects (`recalc_*` flags). Random helpers use `rand()` (non-deterministic/low-quality unless seeded/controlled). Enum/type naming (`tgp_color_enc`) can be visually confusing.
- **Study notes**: Read `struct tpg_data` fields first; most API calls mutate it and trigger deferred recomputation.

### FILE: `sources/multimedia/v4l-utils/utils/common/v4l2-tpg.patch`
- **Purpose**: Porting patch showing adaptation from kernel module-style TPG code to user-space/common library form.
- **Important symbols/config**: include-path swaps (`<media/tpg/v4l2-tpg.h>` → local headers), removal of `EXPORT_SYMBOL_GPL` and `MODULE_*`, replacement of kernel APIs with libc-compatible shims in header.
- **Dependencies**: Existing upstream kernel-style sources as patch base.
- **Integration role**: Documents provenance and major refactor decisions enabling standalone v4l-utils build.
- **Risks**: Divergence from upstream kernel TPG over time; manual forward-port effort needed when syncing future changes.
- **Study notes**: Valuable for understanding why `v4l2-tpg.h` contains compatibility wrappers (`vzalloc`, `vfree`, `pr_info`, random/clamp helpers).

