# Research: sources/graphics/mesa/src/util/u_gralloc/u_gralloc_imapper4_api.cpp

Source group: `group-021798-394c09be690a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/util/u_gralloc/meson.build`
- **Purpose:** Builds the internal static library `_mesa_u_gralloc` and exposes it as `idep_u_gralloc`.
- **Key symbols/config:** `USE_IMAPPER4_METADATA_API` is added when either `dep_android_ui` (imapper5 source) or `dep_android_mapper4` (imapper4 source) is found; `cpp_std=c++17` is required for those paths; `HAS_FREEDRENO` is enabled when freedreno Vulkan or Gallium is built.
- **Dependencies/integration:** Always depends on `dep_android`; conditionally adds `dep_android_mapper4`; compiles a mixed C/C++ source set for runtime backend probing.
- **Risks:** Build-time feature selection controls runtime behavior; misdetected Android deps can silently exclude richer metadata paths.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc.c`
- **Purpose:** Public runtime dispatcher/cache for gralloc backends and common wrapper APIs.
- **Key symbols/config:** `u_grallocs[]` backend preference order is CrOS -> IMapper -> libdrm -> QCOM -> fallback; guarded by `USE_IMAPPER4_METADATA_API`.
- **Dependencies/integration:** Uses `simple_mtx` global lock and per-type cache (`u_gralloc_cache`) with refcounting; validates required ops (`get_buffer_basic_info`, `destroy`) on create.
- **Risks:** `u_gralloc_destroy()` asserts with `ARRAY_SIZE(u_grallocs)` after iterating `u_gralloc_cache`; debug builds could assert if an unknown pointer is passed. `U_GRALLOC_TYPE_AUTO` caching is separate from concrete type caching, so duplicate backend instances can exist across request modes.
- **Study notes:** Color info has a safe default path when backend lacks `get_buffer_color_info`; front-buffer usage returns `-ENOTSUP` if unsupported.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc.h`
- **Purpose:** External API contract for Mesa Android gralloc helpers.
- **Key symbols/config:** `u_gralloc_buffer_handle` carries `native_handle_t*`, `hal_format`, `pixel_stride`; `u_gralloc_buffer_basic_info` supports up to 4 planes; `u_gralloc_type` enumerates AUTO/GRALLOC4/CROS/LIBDRM/QCOM/FALLBACK.
- **Dependencies/integration:** Pulls Android native handle and Gallium `mesa_interface.h` YUV enums used by color-info APIs.
- **Risks:** Plane array sizes are fixed; callers/backends must honor capacity and consistent plane counts.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc_cros_api.c`
- **Purpose:** CrOS-specific gralloc0 backend using `perform` ops to fetch canonical DRM metadata.
- **Key symbols/config:** `CROS_GRALLOC_DRM_GET_BUFFER_INFO/GET_USAGE/GET_BUFFER_COLOR_INFO`; module name match `"CrOS Gralloc"` gates backend activation.
- **Dependencies/integration:** Uses `hw_get_module(GRALLOC_HARDWARE_MODULE_ID)` and `gralloc_module_t->perform`; maps Android dataspace/chroma values to `__DRI` color enums.
- **Risks:** Locally copied dataspace/chroma constants must track AIDL evolution (explicitly noted in file comments). If `perform` calls fail, behavior falls back to conservative defaults.
- **Study notes:** This backend is intentionally preferred for speed versus IMapper4.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc_fallback.c`
- **Purpose:** Legacy fallback backend deriving buffer info from HAL format/pixel stride and optional `lock_ycbcr`.
- **Key symbols/config:** `fallback_gralloc_get_yuv_info()` + `bufferinfo_from_ycbcr()` for YUV; freedreno-specific UBWC modifier detection behind `HAS_FREEDRENO`.
- **Dependencies/integration:** Uses `hardware/gralloc.h`, `lock_ycbcr/unlock`, and helper mappings in `u_gralloc_internal.c`.
- **Risks:** `get_native_buffer_fds()` writes into `fds[3]` while iterating `handle->numFds` without a local bound check. Non-YUV path forces single-plane assumptions and may miss multi-plane compression metadata.
- **Study notes:** `HAL_PIXEL_FORMAT_IMPLEMENTATION_DEFINED` uses a known workaround (`-EAGAIN` path) tied to long-standing Android limitations.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc_imapper4_api.cpp`
- **Purpose:** HIDL IMapper v4 metadata backend (FourCC/modifier/plane layouts/color/front-buffer usage).
- **Key symbols/config:** `GetMetadata`, `GetPlaneLayouts`, `MetadataType_*` decoders from `android::gralloc4`; compile-time `ANDROID_API_LEVEL` gates some chroma enums and front-buffer usage support.
- **Dependencies/integration:** Depends on AIDL graphics common types + HIDL mapper v4 service (`IMapper::getService()`).
- **Risks:** Color output fields are only set when optional metadata is present; missing metadata can leave parts of `out` effectively unspecified. Plane-to-fd mapping assumes `offset==0` means new dma-buf boundary.
- **Study notes:** Returns hard errors (`-EINVAL`) on most decode failures, so callers need robust fallback sequencing (already provided by backend order).

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc_imapper5_api.cpp`
- **Purpose:** Newer mapper path via `GraphicBufferMapper` APIs (used when Android UI dep is available).
- **Key symbols/config:** `GraphicBufferMapper::getPixelFormatFourCC/getPixelFormatModifier/getPlaneLayouts/getChromaSiting/getDataspace`; same YUV mapping logic as imapper4.
- **Dependencies/integration:** Uses AIDL chroma enums plus `ui/GraphicBufferMapper.h`; create path accepts mapper versions `>= GRALLOC_4`.
- **Risks:** `mapper5_get_buffer_color_info()` treats chroma/dataspace fetch failures as hard errors, unlike more permissive fallback-default behavior in other backends. Version gate checks `>= GRALLOC_4`, so “imapper5” code may run on mixed-version environments.
- **Study notes:** Front-buffer usage is compile-time gated at API 33+, same as imapper4.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc_internal.c`
- **Purpose:** Shared format-conversion and legacy YUV interpretation helpers.
- **Key symbols/config:** `droid_yuv_formats[]`, `is_hal_format_yuv()`, `get_hal_format_bpp()`, `get_fourcc_from_hal_format()`, `bufferinfo_from_ycbcr()`.
- **Dependencies/integration:** Central helper layer used by fallback/QCOM paths for format, stride, and plane offset derivation.
- **Risks:** Duplicate lookup keys in `droid_yuv_formats` for `IMPLEMENTATION_DEFINED + YCrCb + step=1` make later entries unreachable due to first-match return. `android_ycbcr` pointer-to-offset casting into `int` offsets may truncate on edge cases.
- **Study notes:** Multiple comments document temporary hacks tied to Android issue `32077885`.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc_internal.h`
- **Purpose:** Internal ABI for backend implementations.
- **Key symbols/config:** `u_gralloc_ops` vtable; backend factory declarations; helpers for legacy gralloc conversions.
- **Dependencies/integration:** Bridges public API (`u_gralloc.h`) with backend-specific source files; `USE_IMAPPER4_METADATA_API` gates IMapper factory declaration.
- **Risks:** Internal and external structs must stay synchronized across C/C++ units; missing op initialization in a backend can cause runtime failures/asserts.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc_libdrm.c`
- **Purpose:** Compatibility backend for legacy libdrm `gralloc_handle_t`-style allocators (`GBM Memory Allocator`).
- **Key symbols/config:** Hard module-name match; validates handle magic/version constants; supplements info with `handle->modifier` and `handle->stride`.
- **Dependencies/integration:** Includes copied `u_gralloc_libdrm.h` header layout; instantiates fallback backend as helper.
- **Risks:** Return code from helper `u_gralloc_get_buffer_basic_info(gr->fallback_gralloc, ...)` is ignored, so failures may be masked. Uses asserts on handle invariants (debug-abort behavior on malformed handles).
- **Study notes:** Explicitly marked as non-recommended for new distributions.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc_libdrm.h`
- **Purpose:** Local copy of legacy Android gralloc handle layout from libdrm.
- **Key symbols/config:** `struct gralloc_handle_t`, `GRALLOC_HANDLE_VERSION`, `GRALLOC_HANDLE_MAGIC`, fd/int count macros.
- **Dependencies/integration:** Required by libdrm backend to decode private handle fields (modifier/stride/etc.).
- **Risks:** ABI coupling risk: if runtime allocator handle diverges from this copied struct, parsing becomes invalid.

### `sources/graphics/mesa/src/util/u_gralloc/u_gralloc_qcom.c`
- **Purpose:** Qualcomm legacy gralloc backend using vendor `perform` ops (gralloc0/gralloc1).
- **Key symbols/config:** Vendor module identity checks (`name`/`author` pairs); `GRALLOC_MODULE_PERFORM_GET_STRIDE`, `_GET_YUV_PLANE_INFO`, `_GET_UBWC_FLAG`; `GRALLOC1_FUNCTION_PERFORM`.
- **Dependencies/integration:** Opens `gralloc1_device_t` for newer module API, otherwise uses `gralloc_module_t->perform`; maps HAL formats via shared internal helpers.
- **Risks:** Variadic `perform` function-pointer casting is fragile across ABI changes; strict module string matching may miss near-compatible forks. Creates a fallback gralloc helper but core path mostly uses direct QCOM perform calls.
- **Study notes:** Includes runtime probe (`GET_STRIDE` on test dimensions) to ensure required perform support before enabling backend.

