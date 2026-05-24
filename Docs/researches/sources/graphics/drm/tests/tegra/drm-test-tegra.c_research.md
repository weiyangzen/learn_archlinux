# Research: sources/graphics/drm/tests/tegra/drm-test-tegra.c

Source group: `group-020542-fe38a4cbccbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/drm/tests/tegra/.gitignore`
- **Purpose:** Ignore locally built Tegra test binaries (`tegra-gr2d-fill`, `tegra-openclose`).
- **Integration role:** Keeps test build artifacts out of version control.
- **Risk/study note:** If new test executables are added but not ignored, repo noise increases.

## `sources/graphics/drm/tests/tegra/drm-test-tegra.c`
- **Purpose:** Implements Tegra-specific test helpers for GR2D channel lifecycle and rectangle fill via raw HOST1X command stream.
- **Important symbols/config:** `drm_tegra_gr2d_open/close/fill`; uses `DRM_TEGRA_GR2D`; emits `HOST1X_OPCODE_*`; submits job and waits fence.
- **Dependencies:** `tegra.h` libdrm_tegra APIs (channel/map/job/pushbuf/relocate), shared framebuffer wrapper (`drm_framebuffer`).
- **Integration role:** Backend used by `gr2d-fill.c` to exercise hardware 2D engine.
- **Risks:** Several early-return paths in `drm_tegra_gr2d_fill()` skip unmap/job free (leak risk). Assumes framebuffer `data` is `drm_tegra_bo*`.
- **Study notes:** Good minimal example of hand-authored pushbuffer sequence for GR2D destination fill.

## `sources/graphics/drm/tests/tegra/drm-test-tegra.h`
- **Purpose:** Declares GR2D test API and HOST1X opcode macros.
- **Important symbols/config:** `HOST1X_OPCODE_SETCL/INCR/NONINCR/MASK/IMM/EXTEND`; `HOST1X_CLASS_GR2D`; `struct drm_tegra_gr2d`.
- **Dependencies:** `drm-test.h`, `tegra.h`.
- **Integration role:** Contract layer between generic tests and Tegra GR2D implementation.
- **Risks:** Duplicates HOST1X macro definitions also present in `host1x.h` (potential drift).
- **Study notes:** Macros encode packet format; useful for understanding command stream assembly.

## `sources/graphics/drm/tests/tegra/drm-test.c`
- **Purpose:** Generic DRM KMS utility layer: open screen, create/remove FB, set CRTC, open/close DRM master.
- **Important symbols/config:** `drm_screen_open/close`, `drm_framebuffer_new/free`, `drm_screen_set_framebuffer`, `drm_open/close`.
- **Dependencies:** libdrm KMS APIs (`drmMode*`, `drmSetMaster`), `drm_fourcc.h`.
- **Integration role:** Shared test infrastructure for display-facing tests like `gr2d-fill`.
- **Risks:** Error path leak in `drm_framebuffer_new()` if `drmModeAddFB2` fails (allocated `fb` not freed). Connector probing only handles first working connected output.
- **Study notes:** Captures and restores original CRTC framebuffer to avoid leaving display state altered.

## `sources/graphics/drm/tests/tegra/drm-test.h`
- **Purpose:** Defines generic test-side abstractions for screen and framebuffer.
- **Important symbols/config:** `struct drm_screen`, `struct drm_framebuffer`, prototypes for KMS helper functions.
- **Dependencies:** `xf86drmMode.h`.
- **Integration role:** Shared interface consumed by Tegra test programs and Tegra-specific helper layer.
- **Risks:** `void *data` in framebuffer is untyped payload; correctness depends on caller convention.
- **Study notes:** `drm_screen` stores prior mode/FB for restoration on close.

## `sources/graphics/drm/tests/tegra/gr2d-fill.c`
- **Purpose:** End-to-end test that allocates BO, displays it, then fills center rectangle via GR2D.
- **Important symbols/config:** Uses `DRM_FORMAT_XRGB8888`, `drm_tegra_bo_*`, `drm_framebuffer_*`, `drm_tegra_gr2d_fill`.
- **Dependencies:** `drm-test-tegra.h`, `tegra.h`, libdrm mode-setting helpers.
- **Integration role:** Functional demo/test for GR2D path plus KMS presentation.
- **Risks:** Uses `argv[1]` without argc check; many failure paths return early without cleanup (fd/context/channel/BO leaks).
- **Study notes:** Sequence: open DRM master -> pick screen -> create Tegra context -> BO -> FB -> set CRTC -> GR2D draw -> teardown.

## `sources/graphics/drm/tests/tegra/host1x.h`
- **Purpose:** Small HOST1X helper header used by VIC tests.
- **Important symbols/config:** `HOST1X_OPCODE_SETCL`, `HOST1X_OPCODE_INCR`, `HOST1X_CLASS_VIC`.
- **Dependencies:** none beyond consumers.
- **Integration role:** Shared packet macros for VIC pushbuffer emitters.
- **Risks:** Partial macro set vs `drm-test-tegra.h` full set; duplication can diverge.
- **Study notes:** Encodes method submission protocol for host1x engines.

## `sources/graphics/drm/tests/tegra/meson.build`
- **Purpose:** Builds Tegra test static libs and executables.
- **Important symbols/config:** `libdrm_test`, `libdrm_test_tegra`; executables `tegra-openclose`, `tegra-gr2d-fill`, `tegra-syncpt-*`, `tegra-vic-*`.
- **Dependencies:** `libdrm`, `libdrm_tegra`, include dirs `inc_root/inc_drm/inc_tegra`.
- **Integration role:** Wiring between common helpers and specific tests.
- **Risks:** Test install gated by `with_install_tests`; missing symbols if lib composition changes.
- **Study notes:** `libdrm_test_tegra` bundles VIC version backends (`vic30/40/41/42`).

## `sources/graphics/drm/tests/tegra/openclose.c`
- **Purpose:** Smoke test: open DRM node, print DRM version, create/close Tegra context.
- **Important symbols/config:** default device `/dev/dri/card0`; uses `drmGetVersion`, `drm_tegra_new`.
- **Dependencies:** libc `open/close`, libdrm core, `tegra.h`.
- **Integration role:** Basic bring-up sanity check before deeper channel/job tests.
- **Risks:** Minimal error reporting; exits on failure without detailed diagnostics.
- **Study notes:** Useful to verify permissions/device and driver identity quickly.

## `sources/graphics/drm/tests/tegra/syncpt-timeout.c`
- **Purpose:** Syncpoint timeout behavior test by creating mismatch between pushed and completed sync increments.
- **Important symbols/config:** `channel_open()` tries VIC then GR2D; `drm_tegra_pushbuf_sync_cond(...IMMEDIATE)` then `drm_tegra_pushbuf_sync(syncpt, 1)`; wait `250000`.
- **Dependencies:** `tegra.h`, render node default `/dev/dri/renderD128`.
- **Integration role:** Exercises synchronization/fence wait semantics and timeout/error path.
- **Risks:** Some failure paths skip freeing allocated objects (syncpt/drm/fd/channel/job).
- **Study notes:** Comment clarifies non-empty stream requirement; intentionally manipulates syncpoint expectations.

## `sources/graphics/drm/tests/tegra/syncpt-wait.c`
- **Purpose:** Positive syncpoint wait test with immediate sync condition and long wait timeout.
- **Important symbols/config:** Similar to timeout test but no extra `drm_tegra_pushbuf_sync`; wait `250000000`.
- **Dependencies:** `tegra.h`.
- **Integration role:** Baseline job submit/wait success case for syncpoint signaling.
- **Risks:** Same cleanup gaps on early returns.
- **Study notes:** Pair with `syncpt-timeout.c` to compare success vs timeout/failure semantics.

## `sources/graphics/drm/tests/tegra/vic-blit.c`
- **Purpose:** VIC pipeline demo/test: clear input, fill region, blit input to output, dump pixels.
- **Important symbols/config:** `clear()/fill()/blit()` helpers, `vic->ops->*`, sync condition `DRM_TEGRA_SYNC_COND_OP_DONE`, format `VIC_PIXEL_FORMAT_A8R8G8B8`.
- **Dependencies:** `tegra.h`, `host1x.h`, `vic.h`.
- **Integration role:** Functional test of VIC compositing backend abstraction plus per-version ops.
- **Risks:** Extensive early returns with partial cleanup; relies on very small 16x16 test image only.
- **Study notes:** Good reference for composing multiple VIC operations across separate jobs.

## `sources/graphics/drm/tests/tegra/vic-clear.c`
- **Purpose:** VIC clear-only test with pre/post memory dump.
- **Important symbols/config:** Creates output image, initializes BO to `0xff`, calls `vic_clear` + `execute`, waits completion.
- **Dependencies:** `util_math.h`, `tegra.h`, `host1x.h`, `vic.h`.
- **Integration role:** Simplest VIC command execution path validation.
- **Risks:** Early-return cleanup gaps; prints raw image bytes only practical for tiny surfaces.
- **Study notes:** Demonstrates manual BO map/unmap around VIC operation setup.

## `sources/graphics/drm/tests/tegra/vic-flip.c`
- **Purpose:** VIC pipeline demo/test: clear + fill + vertical flip into output image.
- **Important symbols/config:** `flip()` calls `vic->ops->flip`; output flip also supported in config per backend.
- **Dependencies:** `tegra.h`, `host1x.h`, `vic.h`.
- **Integration role:** Verifies transform path in VIC backend implementations.
- **Risks:** Same resource cleanup weaknesses; typo in error string (`failed ot fill`).
- **Study notes:** Mirrors `vic-blit.c`, making cross-diff useful for understanding op-specific config changes.

## `sources/graphics/drm/tests/tegra/vic.c`
- **Purpose:** Core VIC abstraction glue: format lookup, image allocation/mapping, version dispatch, utility wrappers.
- **Important symbols/config:** `vic_format_get_info`, `vic_image_new/free/dump`, `vic_new` switch on channel version (`0x40/0x21/0x18/0x19`), `vic_clear`.
- **Dependencies:** `util_math.h`, `tegra.h`, `host1x.h`, backend constructors `vic30_new...vic42_new`.
- **Integration role:** Central hub connecting generic test apps to generation-specific VIC implementations.
- **Risks:** Only one format in lookup table (`A8R8G8B8`); debug `printf` left in allocator; returns `0` instead of `NULL` in format lookup (works but stylistically weak).
- **Study notes:** `stride = ALIGN(width, 256)` and fixed alignment are key memory layout assumptions.

## `sources/graphics/drm/tests/tegra/vic.h`
- **Purpose:** Public VIC test API and shared constants/helpers.
- **Important symbols/config:** pixel/block/blend/frame-format enums; `VIC_PUSH_METHOD`/`VIC_PUSH_BUFFER`; `struct vic_ops`, `struct vic`, `struct vic_image`.
- **Dependencies:** `host1x.h` and libdrm_tegra types/functions.
- **Integration role:** Common contract used by all VIC backends and VIC test executables.
- **Risks:** Some constants duplicated in version-specific headers; inline helpers don’t propagate relocate errors.
- **Study notes:** `vic_ops` is the main polymorphic layer for per-hardware command programming.

## `sources/graphics/drm/tests/tegra/vic30.c`
- **Purpose:** VIC v0x40 backend implementation (fill/blit/flip/execute/new/free).
- **Important symbols/config:** Programs `ConfigStruct` (from `vic30.h`), emits methods `NVA0B6_*`, allocates config/filter/hist BOs, maintains syncpoint.
- **Dependencies:** `private.h` (`container_of`), `tegra.h`, `vic.h`, `vic30.h`.
- **Integration role:** Oldest supported VIC generation in dispatcher.
- **Risks:** Error paths in `vic30_new()` leak partially allocated resources; duplicate assignment `ChromaWidth` appears where `ChromaHeight` likely intended.
- **Study notes:** `execute()` binds config/hist/output/input buffers then triggers `EXECUTE`.

## `sources/graphics/drm/tests/tegra/vic30.h`
- **Purpose:** Massive register/config layout definition for VIC30-era compositor.
- **Important symbols/config:** method IDs `NVA0B6_*`; packed bitfield structs (`SurfaceList*`, `Blending*`, `FetchControl*`), top-level `ConfigStruct`.
- **Dependencies:** `stdint.h`.
- **Integration role:** ABI-accurate memory image consumed by `vic30.c` and hardware.
- **Risks:** Bitfield packing/endian/compiler-layout sensitivity; very hard to validate manually.
- **Study notes:** This file is effectively a hardware spec transcription; compare with newer `vic40+` headers for evolution.

## `sources/graphics/drm/tests/tegra/vic40.c`
- **Purpose:** VIC v0x21 backend implementation with updated config schema.
- **Important symbols/config:** uses `vic40.h` `ConfigStruct`; methods `NVB0B6_*`; supports fill/blit/flip/execute/free/new.
- **Dependencies:** `private.h`, `tegra.h`, `vic.h`, `vic40.h`.
- **Integration role:** Mid-generation backend selected by `vic_new()` for channel version `0x21`.
- **Risks:** Same partial-cleanup leaks on constructor failures; several `/* XXX */` placeholders (`BlkHeight`, `CacheWidth`) indicate incomplete tuning.
- **Study notes:** Compared to VIC30, config is slot-based (`slotStruct`) rather than older surface list scheme.

## `sources/graphics/drm/tests/tegra/vic40.h`
- **Purpose:** Register constants and packed config structures for VIC40/NVB0B6 compositor.
- **Important symbols/config:** `NVB0B6_*` methods; structs `SlotConfig`, `OutputConfig`, `OutputSurfaceConfig`, `SlotStruct`, top-level `ConfigStruct`.
- **Dependencies:** `stdint.h`.
- **Integration role:** Data schema written by `vic40.c` then consumed by hardware through mapped config BO.
- **Risks:** Same C bitfield portability caveats; huge surface area for silent field misprogramming.
- **Study notes:** Introduces clearer separation of output config, slot config, and pipe config.

## `sources/graphics/drm/tests/tegra/vic41.c`
- **Purpose:** VIC v0x18 backend implementation (largely VIC40-like, with method/filter differences).
- **Important symbols/config:** methods `NVB1B6_*`; writes filter/config/output/input offsets; alpha values shifted to 8-bit style (`255`) in several fields.
- **Dependencies:** `private.h`, `tegra.h`, `vic.h`, `vic41.h`.
- **Integration role:** Backend for channel version `0x18`.
- **Risks:** Constructor error-path leaks; mixed 8-bit vs 10-bit value conventions may be easy to misuse if copied across versions.
- **Study notes:** Input surface method addressing uses macro + `(i * 3) * 4` stride logic.

## `sources/graphics/drm/tests/tegra/vic41.h`
- **Purpose:** VIC41 register map and packed config/filter/history/status structures.
- **Important symbols/config:** `NVB1B6_*` methods (including per-slot surface offsets); `ConfigStruct`, `FilterStruct`, CRC/history/status-related structs.
- **Dependencies:** `stdint.h`.
- **Integration role:** Hardware-facing layout for `vic41.c`.
- **Risks:** Extremely dense bitfield declarations; one typo or wrong unit can break operation silently.
- **Study notes:** Extends VIC40 model with richer filter/history plumbing and larger slot arrays.

## `sources/graphics/drm/tests/tegra/vic42.c`
- **Purpose:** VIC v0x19 backend implementation, very similar to VIC41 with class/method differences.
- **Important symbols/config:** methods `NVC5B6_*`; fill/blit/flip/execute/new/free.
- **Dependencies:** `private.h`, `tegra.h`, `vic.h`, `vic42.h`.
- **Integration role:** Newest backend selected by `vic_new()` for version `0x19`.
- **Risks:** Same constructor cleanup issues; copy-heavy implementation increases divergence/bug propagation risk.
- **Study notes:** Good candidate for refactor with shared helpers across `vic41.c`/`vic42.c`.

## `sources/graphics/drm/tests/tegra/vic42.h`
- **Purpose:** VIC42 register and structure definitions; supersets prior generations, including geotransform/TNR3 parameter blocks.
- **Important symbols/config:** `NVC5B6_*` methods; core slot/output structs plus `GeoTranConfigParamStruct`, `TNR3ConfigParamStruct`, `GeoTranConfigStruct`.
- **Dependencies:** `stdint.h`.
- **Integration role:** Hardware config schema for VIC42 path, though many advanced structs are not exercised in shown C code.
- **Risks:** Very large, low-level bitfield surface with high maintenance cost and portability concerns.
- **Study notes:** Indicates intended support for advanced pipeline features (warp, sobel, temporal NR), beyond current basic fill/blit/flip tests.

