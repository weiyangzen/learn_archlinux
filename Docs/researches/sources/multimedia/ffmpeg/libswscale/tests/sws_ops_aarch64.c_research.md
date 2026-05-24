# Research: sources/multimedia/ffmpeg/libswscale/tests/sws_ops_aarch64.c

Source group: `group-023622-bd2d4178a635`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libswscale/tests/.gitignore`
- **Purpose**: Ignores test binaries generated in this directory (`colorspace`, `floatimg_cmp`, `pixdesc_query`, `swscale`, `sws_ops`, `sws_ops_aarch64`).
- **Important config**: Leading `/` means entries are anchored to this tests directory, not recursive matches.
- **Dependencies/Integration**: Tied to build targets for libswscale test executables.
- **Risks**: If new test binaries are added and not listed, repo cleanliness/noise regresses.
- **Study notes**: Good quick index of expected standalone test tools.

---

### FILE: `sources/multimedia/ffmpeg/libswscale/tests/colorspace.c`
- **Purpose**: Memory-corruption guard test for many RGB/BGR conversion helpers from `rgb2rgb`.
- **Important symbols/config**:
  - `SIZE`, `srcByte`, `dstByte`: sentinel buffer patterning.
  - `func_info[]`: table of conversion functions + source/destination bytes-per-pixel.
  - Sweeps `width`, `srcOffset`, `dstOffset` to stress boundary behavior.
- **Dependencies**: `libavutil/mem.h` (`av_malloc`), `libswscale/swscale.h`, `libswscale/rgb2rgb.h`, `ff_sws_rgb2rgb_init()`.
- **Integration role**: Regression test for low-level pixel converters used by swscale paths; returns number of failing converters (nonzero on failure).
- **Risks**:
  - Only checks overwrite behavior, not conversion correctness.
  - Fixed buffer/offset ranges may miss some edge cases.
- **Study notes**: Useful template for sentinel-based fuzz-like bounds testing with deterministic loops.

---

### FILE: `sources/multimedia/ffmpeg/libswscale/tests/floatimg_cmp.c`
- **Purpose**: Round-trip precision test for floating-point pixel formats: `inFormat -> dstFormat -> inFormat`, then diff statistics.
- **Important symbols/config**:
  - `pix_fmts[]`: destination formats tested against float input.
  - CLI: `-pixel_format`, `-size`, `-ref`; fallback mode uses random GBRPF32LE data.
  - Reports `avg/min/max` absolute float diff.
- **Dependencies**: `libavutil` image helpers (`av_image_fill_linesizes`), pixfmt parsing/desc, RNG (`AVLFG`), endian reads, plus `sws_getContext/sws_scale`.
- **Integration role**: Measures numeric degradation across conversion pipelines; helpful for quality/regression comparisons across formats.
- **Risks**:
  - Diff-only metrics (no perceptual metric like SSIM here).
  - Deterministic RNG seed (`1`) gives reproducibility but limited coverage.
  - Reads reference raw float planes with expected width/packing assumptions.
- **Study notes**: Good place to add format-specific thresholds if future CI gating requires pass/fail criteria.

---

### FILE: `sources/multimedia/ffmpeg/libswscale/tests/pixdesc_query.c`
- **Purpose**: Dumps pixel-format sets matching internal swscale classification predicates.
- **Important symbols/config**:
  - `query_tab[]`: maps class names to predicate functions (`isYUV`, `isPlanarRGB`, etc.).
  - Normalizes legacy alias names for `RGB32/BGR32` variants.
  - Sorts names (`qsort`) for stable output.
- **Dependencies**: `swscale_internal.h` predicates, `av_pix_fmt_desc_next/get_id`, `av_dynarray_add`, `av_free`.
- **Integration role**: Introspection/debug utility for validating pixel-format taxonomy used by swscale decision logic.
- **Risks**:
  - Depends on internal APIs; refactors in `swscale_internal.h` can break it.
  - Output semantics follow predicate logic changes, so historical diffs can be noisy.
- **Study notes**: Useful for quickly checking how a new pixel format is classified across multiple predicate families.

---

### FILE: `sources/multimedia/ffmpeg/libswscale/tests/sws_ops.c`
- **Purpose**: Enumerates and prints/summarizes generated swscale operation pipelines (`SwsOpList`) across format pairs.
- **Important symbols/config**:
  - `-src/-dst/-v/-summarize` CLI.
  - `backend_print` + `print_ops()`: dummy compile backend that logs op lists.
  - Retries with split passes when filter ops are present (`AVERROR(ENOTSUP)` trigger).
  - `register_op()` canonicalizes variable fields before description dedup.
- **Dependencies**: Internal ops stack (`ops.h`, `ops_dispatch.h`, `format.h`), tree storage (`AVTree`), op enumeration/compilation internals.
- **Integration role**: Developer-facing visibility into new ops framework planning/compilation behavior; supports both per-path dump and global op-type summary.
- **Risks**:
  - Strong coupling to evolving internal ops API and enum semantics.
  - Summary mode intentionally strips constants, so it can hide parameter-level regressions.
- **Study notes**: Read alongside `ff_sws_enum_ops`/`ff_sws_enum_op_lists` to understand graph planner output surfaces.

---

### FILE: `sources/multimedia/ffmpeg/libswscale/tests/sws_ops_aarch64.c`
- **Purpose**: Auto-generates unique AArch64 op-implementation parameter entries by enumerating op lists and mapping to backend impl params.
- **Important symbols/config**:
  - Directly includes implementation C files: `aarch64/ops_impl.c`, `aarch64/ops_impl_conv.c`.
  - `aarch64_collect_op()` stores deduplicated `SwsAArch64OpImplParams` in `AVTree`.
  - `register_op()` converts each generic op (`convert_to_aarch64_impl`), includes both `fmla` variants for linear ops.
  - Emits C-like initializer lines to stdout.
- **Dependencies**: libswscale internal ops chain and AArch64 backend internals, AVTree utilities.
- **Integration role**: Codegen support tool for maintaining generated AArch64 function-parameter tables (`make sws_ops_entries_aarch64` workflow).
- **Risks**:
  - Heavy internal coupling; structure/layout changes in params/fields can silently invalidate generation logic.
  - Fixed serialization buffer (`char buf[256]`) asserts on exhaustion.
- **Study notes**: This is architecture-specific build tooling, not runtime test coverage; useful for backend table regeneration consistency.

---

### FILE: `sources/multimedia/ffmpeg/libswscale/tests/swscale.c`
- **Purpose**: Comprehensive swscale quality/performance harness for format conversion and scaling, including legacy/new paths and optional Vulkan HW path.
- **Important symbols/config**:
  - `struct options`: CLI-driven test matrix control (`-src/-dst/-s/-bench/-flags/-dither/-unscaled/-legacy/-hw/-threads/-p`).
  - Global contexts: `sws_ref_src`, `sws_src_dst`, `sws_dst_out` reused for efficiency.
  - Metrics: SSIM per plane (`get_ssim`), weighted loss (`get_loss`), expected-loss model from quantization noise.
  - Modes: `scale_new`, `scale_legacy`, `scale_hw`; compares against expected/reference loss and logs `worse/WORSE`.
  - Random test sampling via `FFSFC64` and probability `-p`.
- **Dependencies**: Broad `libavutil` surface (frames, CPU flags, hwcontext, timing, RNG, options) + `libswscale`.
- **Integration role**: Main regression/benchmark tool for swscale correctness drift, performance tracking, and new-vs-legacy behavior checks.
- **Risks**:
  - Large matrix can be expensive; probabilistic sampling may miss rare regressions.
  - Expected-loss heuristics simplify perceptual reality; false positives/negatives possible.
  - HW path limited by Vulkan device constraints and format support differences.
- **Study notes**:
  - Start with `run_test()` to understand test flow (`ref -> src -> dst -> out`).
  - Use `-ref` files for baseline comparisons and `-bench` for timing regressions.
  - Signal handler prints aggregate speedup summary on exit, including interrupts.

