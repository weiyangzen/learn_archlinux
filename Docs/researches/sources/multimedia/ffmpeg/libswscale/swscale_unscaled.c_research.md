# Research: sources/multimedia/ffmpeg/libswscale/swscale_unscaled.c

Source group: `group-023613-fcae5c0981fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libswscale/swscale_unscaled.c`

- **Purpose:** Implements unscaled/same-size pixel-format conversion paths and copy helpers, then selects them via `ff_get_unscaled_swscale`.
- **Important symbols/config:**
  - `dithers` + `DITHER_COPY`: ordered/no-dither depth reduction logic for planar copy/conversion.
  - Core wrappers: `planarToNv12Wrapper`, `nv12ToPlanarWrapper`, `planarToP01xWrapper`, `rgbToRgbWrapper`, Bayer wrappers, palette wrappers.
  - Dispatch entry: `ff_get_unscaled_swscale(SwsInternal *c)` sets `c->convert_unscaled` and sometimes `c->dst_slice_align`.
- **Dependencies:** `swscale_internal.h`, `rgb2rgb.h`, pixel-format descriptors (`av_pix_fmt_desc_get`), many low-level helpers (`interleaveBytes`, `yuyvtoyuv420`, `ff_rgb24toyv12`, etc.), plus arch-specific overrides at end (`*_ppc/arm/aarch64`).
- **Integration role:** Fast path layer used when geometry is unchanged (or special-case conversions) to bypass generic scaler/filter pipeline.
- **Risks:**
  - Dispatch order is significant; later `if` blocks can overwrite earlier selected converters.
  - Heavy format/endianness branching increases regression risk when adding formats.
  - Slice/chroma math assumes correct subsampling alignment and valid strides.
- **Study notes:** Start from `ff_get_unscaled_swscale`, then trace each selected wrapper family (YUV planar/semi-planar, RGB packed/planar, Bayer, palette, endian swap).

## FILE: `sources/multimedia/ffmpeg/libswscale/swscaleres.rc`

- **Purpose:** Windows DLL resource metadata for `libswscale`.
- **Important symbols/config:** `VERSIONINFO`, `LIBSWSCALE_VERSION_*`, `FFMPEG_VERSION`, `BUILDSUF`, `SLIBSUF`, `CONFIG_THIS_YEAR`.
- **Dependencies:** `libswscale/version.h`, `libavutil/ffversion.h`, `config.h`, Windows resource toolchain.
- **Integration role:** Feeds file/product version strings shown by Windows and packaging tooling.
- **Risks:** Metadata drift if build/version macros are inconsistent.
- **Study notes:** Cross-check with `version.h`/`version_major.h` when changing release/version policy.

## FILE: `sources/multimedia/ffmpeg/libswscale/utils.c`

- **Purpose:** Core swscale context lifecycle and initialization logic: format handling, filter construction, colorspace/range setup, threading, cascaded contexts, and public vector/filter utilities.
- **Important symbols/config:**
  - Context creation/init: `sws_alloc_context`, `sws_init_context`, `ff_sws_init_single_context`, `sws_getContext`, `sws_getCachedContext`.
  - Filter generation: `initFilter`, `ff_shuffle_filter_coefficients`.
  - Colorspace: `sws_setColorspaceDetails`, `sws_getColorspaceDetails`, `fill_rgb2yuv_table`, JPEG/XYZ/0alpha handlers.
  - Cascading/fallback: RETCODE cascade handling, intermediate RGB/gamma contexts.
  - Threading: `context_init_threaded` with slice contexts.
  - Utility API: `SwsVector` alloc/ops/free and default filter builders.
- **Dependencies:** Extensive `libavutil` CPU/pixdesc/thread/memory APIs, `swscale_internal.h`, `rgb2rgb.h`, optional Vulkan ops, arch CPU feature macros.
- **Integration role:** Main orchestration point deciding fast path vs full scaling pipeline and configuring all per-context state consumed by later processing stages.
- **Risks:**
  - Very high branching complexity with many fallback/cascade paths.
  - Subtle behavior coupling between flags (`SWS_*`), chroma subsampling, endian handling, and pixel-format normalization.
  - Memory/resource ownership is complex (slice contexts, cascaded contexts, generated code buffers, temp images).
- **Study notes:** Read in flow order: `sws_init_context` → `ff_sws_init_single_context` → filter init (`initFilter`) → colorspace setup; separately review cascade triggers and teardown in `sws_freeContext`.

## FILE: `sources/multimedia/ffmpeg/libswscale/version.c`

- **Purpose:** Public version/config/license query functions for libswscale.
- **Important symbols/config:** `swscale_version`, `swscale_configuration`, `swscale_license`; compile-time `static_assert` on micro version policy.
- **Dependencies:** `config.h`, `swscale.h`, `version.h`, `FFMPEG_CONFIGURATION`, `FFMPEG_LICENSE`.
- **Integration role:** Stable API surface for runtime introspection by applications.
- **Risks:** Low; mostly macro plumbing.
- **Study notes:** Keep aligned with `version.h` macro semantics and release rules.

## FILE: `sources/multimedia/ffmpeg/libswscale/version.h`

- **Purpose:** Defines library version macros and build identifier.
- **Important symbols/config:** `LIBSWSCALE_VERSION_{MAJOR,MINOR,MICRO}`, `LIBSWSCALE_VERSION_INT`, `LIBSWSCALE_IDENT`.
- **Dependencies:** `libavutil/version.h`, `version_major.h`.
- **Integration role:** Compile-time ABI/API versioning used by code, build scripts, and resources.
- **Risks:** Incorrect bumping breaks ABI expectations.
- **Study notes:** Coordinate with `version_major.h` and downstream packaging metadata.

## FILE: `sources/multimedia/ffmpeg/libswscale/version_major.h`

- **Purpose:** Isolates major version and location for future `FF_API_*` deprecation guards.
- **Important symbols/config:** `LIBSWSCALE_VERSION_MAJOR 9`.
- **Dependencies:** Included by `version.h`.
- **Integration role:** Central ABI-major control point.
- **Risks:** Major changes must match actual ABI break policy.
- **Study notes:** Keep deprecation window macros here when API removals are scheduled.

## FILE: `sources/multimedia/ffmpeg/libswscale/vscale.c`

- **Purpose:** Vertical scaling execution layer wiring filter state to per-format vertical scaler function pointers.
- **Important symbols/config:**
  - `VScalerContext` stores filter arrays, positions, size, MMX mode, and function unions.
  - Processing callbacks: `lum_planar_vscale`, `chr_planar_vscale`, `packed_vscale`, `any_vscale`.
  - Init/wiring: `ff_init_vscale`, `ff_init_vscale_pfn`.
- **Dependencies:** `swscale_internal.h`, function pointer types (`yuv2planarX_fn`, `yuv2packedX_fn`, etc.), descriptor graph (`SwsFilterDescriptor`, `SwsSlice`), filter buffers from `SwsInternal`.
- **Integration role:** Runtime per-slice vertical stage in the swscale filter graph, bridging precomputed filters to optimized conversion kernels.
- **Risks:**
  - Slice index arithmetic and chroma subsample handling are easy to break.
  - Hardcoded descriptor index logic (`idx = c->numDesc - ...`) is flagged by inline FIXME.
  - Optimized packed fast-path predicates are strict; mismatches silently fall back to generic path.
- **Study notes:** Verify descriptor ordering assumptions in graph construction and test with alpha + internal gamma + subsampled chroma combinations.

