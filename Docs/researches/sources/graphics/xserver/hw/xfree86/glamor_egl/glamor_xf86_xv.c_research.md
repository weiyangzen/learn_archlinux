# Research: sources/graphics/xserver/hw/xfree86/glamor_egl/glamor_xf86_xv.c

Source group: `group-022388-d7cf4bf39c71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xfree86/glamor_egl/glamor_xf86_xv.c`

**Purpose**
- Bridges Xorg’s `XF86VideoAdaptor` (Xv API) to glamor’s internal textured-video (`glamor_xv_*`) implementation.
- Acts mostly as a thin adapter layer: Xorg callback signatures in, glamor core calls out.

**Important symbols / configuration**
- `Formats` (`NUM_FORMATS=4`): advertised drawable depths `{15,16,24,30}` with `TrueColor`.
- `DummyEncodingGLAMOR`: single `"XV_IMAGE"` encoding with max size `8192x8192`.
- `glamor_xv_init(ScreenPtr screen, int num_texture_ports)`: main constructor for `XF86VideoAdaptorRec`.
- Callback wrappers:
  - `glamor_xf86_xv_stop_video` → `glamor_xv_stop_video`
  - `glamor_xf86_xv_set/get_port_attribute` → glamor attribute handlers
  - `glamor_xf86_xv_query_image_attributes` → format/stride/offset calculator
  - `glamor_xf86_xv_put_image` → core upload/render path
  - `glamor_xf86_xv_query_best_size`: passthrough (`p_w/p_h = drw_w/drw_h`), no scaling policy.
- Per-port init (`glamor_port_private`): brightness/contrast/saturation/hue=0, gamma=1000, transform_index=0, clip region initialized.

**Dependencies**
- Xorg/Xv types and ABI (`XF86VideoAdaptorRec`, `ScrnInfoPtr`, `DrawablePtr`, `RegionPtr`, `Atom`, etc.).
- Glamor private/core symbols from `glamor_priv.h`:
  - `glamor_xv_core_init`, `glamor_xv_stop_video`, `glamor_xv_put_image`, attribute/image tables and counters.
- `fourcc.h` for pixel format IDs.

**Integration role**
- Registers a textured-video adaptor named `"GLAMOR Textured Video"` for the EGL-backed glamor path.
- Supplies Xv capability metadata plus function pointers so Xv clients can feed YUV/RGB image streams through glamor’s GPU path.

**Risks / caveats**
- Manual contiguous allocation and pointer carving (`XF86VideoAdaptorRec` + `DevUnion[]` + `glamor_port_private[]`) is compact but fragile if struct sizes/ordering assumptions change.
- `QueryBestSize` is intentionally simplistic; advanced scaling/aspect constraints are not expressed here.
- Relies on deeper glamor core for format validation, clipping, and synchronization; adapter layer does little local guarding.

**Study notes**
- Good entry point for understanding how Xv hooks are wired in Xorg drivers.
- Most behavioral logic is not in this file; follow `glamor_xv_*` core functions to study rendering, format handling, and color controls.

---

## FILE: `sources/graphics/xserver/hw/xfree86/glamor_egl/meson.build`

**Purpose**
- Defines build recipe for the `glamoregl` loadable module in the Xorg glamor EGL subtree.

**Important symbols / configuration**
- `glamoregl_src` includes:
  - `../../../glamor/glamor_egl.c`
  - `../../../glamor/glamor_eglmodule.c`
  - `glamor_xf86_xv.c`
- `shared_module('glamoregl', ...)` with:
  - `include_directories: [inc, xorg_inc]`
  - `c_args: xorg_c_args`
  - `install: true`, `install_dir: module_dir`

**Dependencies**
- Meson deps: `common_dep`, `libdrm >= 2.4.46`, `gbm_dep`.
- Link targets: `[glamor, libxserver_glx]`.

**Integration role**
- Pulls Xv adaptor bridge (`glamor_xf86_xv.c`) into the same EGL module as core glamor EGL pieces.
- Ensures runtime-loadable module is linked against DRM/GBM/GLX-side server components needed for hardware-accelerated rendering.

**Risks / caveats**
- Tight version/dependency coupling (`libdrm` floor, GBM presence) can block build/deploy on older systems.
- Relative source paths (`../../../...`) make tree layout assumptions explicit; refactors can break build wiring.

**Study notes**
- This file is the authoritative place to confirm whether Xv bridge code is compiled into `glamoregl`.
- For portability issues, start by auditing `dependency(...)` constraints here before debugging source-level failures.

