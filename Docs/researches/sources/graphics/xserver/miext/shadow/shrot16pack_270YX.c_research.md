# Research: sources/graphics/xserver/miext/shadow/shrot16pack_270YX.c

Source group: `group-022511-ae0f1806acf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/miext/shadow/c2p_core.h`
- **Purpose:** Inline bit-transpose primitives for chunky-to-planar (C2P) conversion used by multiple shadow update backends.
- **Important symbols/config:** `_transp`, `get_mask`, `transp8/transp4/transp4x/transp2/transp2x`; valid mask widths are hardcoded (`1,2,4,8,16`), invalid inputs call `BUG_WARN` via `c2p_unsupported`.
- **Dependencies:** `CARD32`, `BUG_WARN`; assumes big-endian behavior (explicit comment), and caller-provided block layout.
- **Integration role:** Shared low-level kernel for `shafb*` and `shiplan2p*` converters.
- **Risks/study notes:** Endianness and plane ordering are easy to break; unsupported transpose patterns fail only at runtime warning, not compile-time.

## `sources/graphics/xserver/miext/shadow/meson.build`
- **Purpose:** Builds `miext/shadow` objects into `libxserver_miext_shadow` static library and installs `shadow.h` for Xorg SDK builds.
- **Important symbols/config:** `srcs_miext_shadow` list defines compiled backend set; `build_xorg` gate controls header install.
- **Dependencies:** Meson `static_library`, `common_dep`, include dir `inc`.
- **Integration role:** Wiring point that ensures all update/rotation implementations are linked into xserver.
- **Risks/study notes:** Missing source entry silently drops backend functionality; build list includes template-instantiated rotation variants rather than generators.

## `sources/graphics/xserver/miext/shadow/sh3224.c`
- **Purpose:** Converts 32bpp shadow pixels to 24bpp packed output (`shadowUpdate32to24`), optimized for aligned writes.
- **Important symbols/config:** `Get24/Put24` macros branch on `BITMAP_BIT_ORDER`; `sh24_32BltLine` handles unaligned prefix, 4-pixel fast path, tail.
- **Dependencies:** `shadow.h`, `fb.h`, Damage region APIs, `pBuf->window` mapping callback.
- **Integration role:** Specialized update path for devices/framebuffers exposed as 24bpp packed while rendering in 32bpp shadow pixmap.
- **Risks/study notes:** Strict aliasing/alignment assumptions around `CARD32*`; endian/bit-order correctness is platform-sensitive.

## `sources/graphics/xserver/miext/shadow/shadow.c`
- **Purpose:** Core lifecycle and hook management for shadow buffering (`setup`, `add`, `remove`, redisplay triggering).
- **Important symbols/config:** `shadowBufRec` private per-screen via `DevPrivateKey`; wrapped screen funcs: `BlockHandler`, `GetImage`, `CloseScreen`; randr degree-to-bitmask mapping.
- **Dependencies:** Xserver private key API, Damage extension (`DamageCreate/Register/Unregister/Empty`), screen function wrappers.
- **Integration role:** Central coordinator: tracks damage and invokes selected backend `update` to flush shadow pixmap to hardware.
- **Risks/study notes:** Wrapper order is critical; `shadowRemove` ignores passed `pPixmap` identity and clears global state if any pixmap is registered.

## `sources/graphics/xserver/miext/shadow/shadow.h`
- **Purpose:** Public interface and shared types/constants for shadow module.
- **Important symbols/config:** `shadowBufRec`, `ShadowUpdateProc`, `ShadowWindowProc`, `SHADOW_ROTATE_*`, `SHADOW_REFLECT_*`, exported `shadowUpdate*` declarations.
- **Dependencies:** Core Xserver headers (`scrnintstr.h`, damage headers, picture structs).
- **Integration role:** Contract between core manager (`shadow.c`) and format/rotation-specific update implementations.
- **Risks/study notes:** API relies on callback semantics (`window` must map writable output segments correctly); many backends are selected externally, not here.

## `sources/graphics/xserver/miext/shadow/shafb4.c`
- **Purpose:** Update path for Amiga-style 4-plane framebuffer using 32-pixel C2P blocks.
- **Important symbols/config:** `c2p_32x4`, `store_afb4`; plane write order is custom (`d[3],d[1],d[2],d[0]`).
- **Dependencies:** `c2p_core.h`, `fbGetDrawable`, damage boxes, `window` callback with per-row offset/stride.
- **Integration role:** Converts chunky shadow bytes into planar layout expected by AFB4 hardware/memory organization.
- **Risks/study notes:** Plane permutation and `scrLine/off` math are backend-specific and brittle; assumes block rounding to 32 pixels.

## `sources/graphics/xserver/miext/shadow/shafb8.c`
- **Purpose:** 8-plane variant of AFB conversion (32 pixels per C2P unit).
- **Important symbols/config:** `c2p_32x8`, `store_afb8`; nontrivial output plane order (`7,5,3,1,6,4,2,0`).
- **Dependencies:** Same pattern as `shafb4.c`, plus `c2p_core.h`.
- **Integration role:** Flushes shadow damage into 8-bit planar framebuffers.
- **Risks/study notes:** Endian/layout assumptions from C2P core apply; wrong stride/off from callback corrupts multiple planes.

## `sources/graphics/xserver/miext/shadow/shiplan2p4.c`
- **Purpose:** Converts 16 4-bit chunky pixels to interleaved-planar-2p4 format.
- **Important symbols/config:** `c2p_16x4` transpose sequence; `store_iplan2p4` writes two 32-bit words directly.
- **Dependencies:** `c2p_core.h`, 16-bit line addressing (`CARD16 *shaLine`), damage/window APIs.
- **Integration role:** Backend for hardware expecting 2-plane interleaving at 4bpp.
- **Risks/study notes:** `scrLine` and `win` advance are in 16-bit units; easy to misread as byte-based.

## `sources/graphics/xserver/miext/shadow/shiplan2p8.c`
- **Purpose:** Interleaved-planar 2p8 conversion for 16 pixels at a time.
- **Important symbols/config:** `c2p_16x8`, `store_iplan2p8` reorder (`d1,d3,d0,d2`).
- **Dependencies:** `c2p_core.h`, `CARD16` scanline handling, damage/window callbacks.
- **Integration role:** 8bpp interleaved-planar output backend.
- **Risks/study notes:** Mixed 16-bit source stepping with 32-bit transformed words increases maintenance complexity.

## `sources/graphics/xserver/miext/shadow/shpacked.c`
- **Purpose:** Generic packed-pixel copier from shadow pixmap to mapped output window, damage-box bounded.
- **Important symbols/config:** Computes source bit offsets with `FB_SHIFT/FB_MASK`; loops remap window segments when crossing map boundaries.
- **Dependencies:** `fbGetDrawable`, Damage region, `pBuf->window`.
- **Integration role:** Baseline non-rotated packed update path used for many straightforward framebuffer formats.
- **Risks/study notes:** Correctness depends on callback returning coherent `winSize`/offset mapping; partial-window loops are subtle.

## `sources/graphics/xserver/miext/shadow/shplanar.c`
- **Purpose:** Converts packed shadow data into 4-plane planar output (32 4-bit pixels per write group).
- **Important symbols/config:** `GetBits` macro bit-slices one plane from packed words; `PL_SHIFT=7` (128-bit/32-pixel logical unit).
- **Dependencies:** `fbGetStipDrawable`, plane-indexed window offsets `((scr << 4) | plane)`.
- **Integration role:** Legacy planar backend when display memory is organized as separate bitplanes.
- **Risks/study notes:** Dense bit-twiddling is hard to verify; macro-expanded arithmetic is performance-oriented but opaque.

## `sources/graphics/xserver/miext/shadow/shplanar8.c`
- **Purpose:** Planar conversion for “8bpp depth 4” style layout (`shadowUpdatePlanar4x8`).
- **Important symbols/config:** `GetBits` combines bytes from paired source words; `PL_SHIFT=8`.
- **Dependencies:** Same structural dependencies as `shplanar.c`.
- **Integration role:** Alternate planar packing variant with different grouping/stride assumptions.
- **Risks/study notes:** Misunderstanding the 8bpp-depth4 packing model can cause apparent color/plane swaps.

## `sources/graphics/xserver/miext/shadow/shrot16pack.c`
- **Purpose:** Instantiates generic rotation template for 16-bit packed pixels without fixed `ROTATE` macro (base orientation path).
- **Important symbols/config:** `#define FUNC shadowUpdateRotate16`, `#define Data CARD16`, includes `shrotpack.h`.
- **Dependencies:** Entire implementation comes from template header.
- **Integration role:** Exposes one concrete symbol consumed via `shadow.h`.
- **Risks/study notes:** Behavior is template-driven; understanding requires reading `shrotpack.h`.

## `sources/graphics/xserver/miext/shadow/shrot16pack_180.c`
- **Purpose:** 16-bit packed rotation backend for 180°.
- **Important symbols/config:** `FUNC shadowUpdateRotate16_180`, `ROTATE 180`, includes `shrotpack.h`.
- **Dependencies:** Template macros in `shrotpack.h`.
- **Integration role:** Specific rotation target selected by caller/driver.
- **Risks/study notes:** Compile-time macro instantiation prevents runtime validation of rotation math per variant.

## `sources/graphics/xserver/miext/shadow/shrot16pack_270.c`
- **Purpose:** 16-bit packed rotation backend for 270°.
- **Important symbols/config:** `FUNC shadowUpdateRotate16_270`, `ROTATE 270`.
- **Dependencies:** `shrotpack.h` template.
- **Integration role:** Rotated flush path for clockwise/counterclockwise display setups.
- **Risks/study notes:** Any bug in shared template affects all pixel depths and rotations.

## `sources/graphics/xserver/miext/shadow/shrot16pack_270YX.c`
- **Purpose:** 16-bit 270° backend using YX-specialized template (different memory walk strategy).
- **Important symbols/config:** `FUNC shadowUpdateRotate16_270YX`, `ROTATE 270`, includes `shrotpackYX.h`.
- **Dependencies:** `shrotpackYX.h` with full-window base/stride derivation.
- **Integration role:** Optimized/alternate path for specific rotated access patterns.
- **Risks/study notes:** `winStride` inferred by mapping row 0 and row 1; assumes stable linear mapping semantics.

## `sources/graphics/xserver/miext/shadow/shrot16pack_90.c`
- **Purpose:** 16-bit packed rotation backend for 90°.
- **Important symbols/config:** `FUNC shadowUpdateRotate16_90`, `ROTATE 90`.
- **Dependencies:** `shrotpack.h`.
- **Integration role:** Standard quarter-turn rotation writer.
- **Risks/study notes:** Same template-level concerns as other `shrot*pack` instantiations.

## `sources/graphics/xserver/miext/shadow/shrot16pack_90YX.c`
- **Purpose:** 16-bit 90° backend using YX template.
- **Important symbols/config:** `FUNC shadowUpdateRotate16_90YX`, `ROTATE 90`, `shrotpackYX.h`.
- **Dependencies:** YX template + callback stride assumptions.
- **Integration role:** Alternate 90° strategy, likely tuned for device memory traversal.
- **Risks/study notes:** Prefetch/loop unroll in template may help ARM but adds architecture-specific behavior.

## `sources/graphics/xserver/miext/shadow/shrot32pack.c`
- **Purpose:** Instantiates non-fixed-rotate template for 32-bit packed pixels.
- **Important symbols/config:** `FUNC shadowUpdateRotate32`, `Data CARD32`.
- **Dependencies:** `shrotpack.h`.
- **Integration role:** Generic 32-bit rotation-capable packed updater.
- **Risks/study notes:** Shares template logic with 8/16-bit variants; subtle unit-size differences rely on `sizeof(Data)` math.

## `sources/graphics/xserver/miext/shadow/shrot32pack_180.c`
- **Purpose:** 32-bit packed 180° backend.
- **Important symbols/config:** `FUNC shadowUpdateRotate32_180`, `ROTATE 180`.
- **Dependencies:** `shrotpack.h`.
- **Integration role:** Concrete symbol exported via `shadow.h`.
- **Risks/study notes:** No file-local logic; verify in template-level tests.

## `sources/graphics/xserver/miext/shadow/shrot32pack_270.c`
- **Purpose:** 32-bit packed 270° backend.
- **Important symbols/config:** `FUNC shadowUpdateRotate32_270`, `ROTATE 270`.
- **Dependencies:** `shrotpack.h`.
- **Integration role:** Rotation-specific dispatcher target.
- **Risks/study notes:** Same shared-template risk profile.

## `sources/graphics/xserver/miext/shadow/shrot32pack_90.c`
- **Purpose:** 32-bit packed 90° backend.
- **Important symbols/config:** `FUNC shadowUpdateRotate32_90`, `ROTATE 90`.
- **Dependencies:** `shrotpack.h`.
- **Integration role:** Quarter-turn backend for 32bpp paths.
- **Risks/study notes:** Correctness tied to macro mapping (`SCRLEFT/SCRY/FIRSTSHA`) in template.

## `sources/graphics/xserver/miext/shadow/shrot8pack.c`
- **Purpose:** Instantiates base rotation template for 8-bit packed pixels.
- **Important symbols/config:** `FUNC shadowUpdateRotate8`, `Data CARD8`.
- **Dependencies:** `shrotpack.h`.
- **Integration role:** 8bpp rotation-capable copier.
- **Risks/study notes:** Unit conversions are most sensitive at 8-bit due to highest element count per line.

## `sources/graphics/xserver/miext/shadow/shrot8pack_180.c`
- **Purpose:** 8-bit packed 180° backend.
- **Important symbols/config:** `FUNC shadowUpdateRotate8_180`, `ROTATE 180`.
- **Dependencies:** `shrotpack.h`.
- **Integration role:** Dedicated rotated updater function.
- **Risks/study notes:** Template regression would fan out to all similar stubs.

## `sources/graphics/xserver/miext/shadow/shrot8pack_270.c`
- **Purpose:** 8-bit packed 270° backend.
- **Important symbols/config:** `FUNC shadowUpdateRotate8_270`, `ROTATE 270`.
- **Dependencies:** `shrotpack.h`.
- **Integration role:** Rotation matrix member for 8bpp pipelines.
- **Risks/study notes:** Same macro-instantiation maintenance risk.

## `sources/graphics/xserver/miext/shadow/shrot8pack_90.c`
- **Purpose:** 8-bit packed 90° backend.
- **Important symbols/config:** `FUNC shadowUpdateRotate8_90`, `ROTATE 90`.
- **Dependencies:** `shrotpack.h`.
- **Integration role:** 90° packed update for low-depth framebuffers.
- **Risks/study notes:** No independent logic; template coverage is key.

## `sources/graphics/xserver/miext/shadow/shrotate.c`
- **Purpose:** Runtime-general packed rotation/reflection updater (supports rotate + reflect combinations via `pBuf->randr` flags).
- **Important symbols/config:** Direction enums (`LEFT_TO_RIGHT`, etc.), computed `x_dir/y_dir`, step vectors (`shaStepOver*`, `shaStepDown*`), per-pixel bit assembly with `FbScrLeft/FbScrRight`.
- **Dependencies:** `fbGetDrawable`, fb bit macros (`FbBitsMask`, `FB_UNIT`, `FB_SHIFT`), damage/window callback.
- **Integration role:** Flexible path when compile-time specialized templates are not used or when reflect flags matter.
- **Risks/study notes:** Complex coordinate transforms and bit shifts are error-prone; comment acknowledges poor cache behavior for 90/270.

## `sources/graphics/xserver/miext/shadow/shrotpack.h`
- **Purpose:** Macro template implementing packed copy with optional compile-time rotation (`ROTATE`) and datatype (`Data`), generating `FUNC`.
- **Important symbols/config:** Rotation-dependent macros `SCRLEFT/SCRY/SCRWIDTH/FIRSTSHA/SHASTEPX/SHASTEPY`; debug knob `DANDEBUG`.
- **Dependencies:** Requires caller-defined `FUNC`, `Data`, optional `ROTATE`; uses Damage + `pBuf->window`.
- **Integration role:** Code generation mechanism behind most `shrot*pack*.c` files, reducing duplication.
- **Risks/study notes:** Heavy macro metaprogramming obscures control flow; any macro mismatch yields wrong addressing silently.

## `sources/graphics/xserver/miext/shadow/shrotpackYX.h`
- **Purpose:** Alternate rotation template (only 90/270) optimized around destination-stride stepping rather than repeated window remaps.
- **Important symbols/config:** `WINSTART/WINSTEPX/WINSTEPY`; optional ARM `__builtin_prefetch`; unrolled inner loop (16 writes).
- **Dependencies:** Caller-defined `FUNC`, `Data`, `ROTATE` in `{90,270}`; two `window` calls to derive `winStride`.
- **Integration role:** Specialized backend for YX traversal (`*_90YX`, `*_270YX`) likely intended for better memory locality on some devices.
- **Risks/study notes:** Assumes linear relation between mapped row 0 and row 1 pointers; invalid on non-linear/segmented mappings.

