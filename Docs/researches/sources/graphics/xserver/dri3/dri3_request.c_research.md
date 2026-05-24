# Research: sources/graphics/xserver/dri3/dri3_request.c

Source group: `group-022350-80f77a21c0e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/dri3/dri3.c`
- Purpose: Core DRI3 extension bootstrap for Xorg server: per-screen private setup/teardown, extension registration, syncobj resource type creation, and depth/bpp to DRM format mapping.
- Important symbols/configuration: `dri3_screen_private_key`, `dri3_screen_init()`, `dri3_extension_init()`, `dri3_syncobj_type`, `dri3_syncobj_free()`, `drm_format_for_depth()`.
- Dependencies: X server extension framework (`AddExtension`, `CreateNewResourceType`, privates API), `drm_fourcc.h` format constants, PANORAMIX guard.
- Integration role: Establishes global DRI3 availability and wires per-screen DRI3 state so request handlers can resolve screen capabilities.
- Risks: `dri3_extension_init()` hard-fails with `FatalError` on init failure; behavior is intentionally strict but high impact. `drm_format_for_depth()` is limited to a few bpp values.
- Study notes: `dri3_screen_generation` gates extension publication to “at least one initialized DRI3 screen in current server generation”.

### `sources/graphics/xserver/dri3/dri3.h`
- Purpose: Public DRI3 server header defining ABI/versioned screen hooks and syncobj interface.
- Important symbols/configuration: `DRI3_SCREEN_INFO_VERSION 4`; `struct dri3_syncobj` callback vtable; `VERIFY_DRI3_SYNCOBJ`; `dri3_screen_info_rec` function pointers across protocol versions (v1/v2/v4 features).
- Dependencies: DRI3 protocol headers, RandR types, X server core types.
- Integration role: Contract between DDX driver/backend and DRI3 core; drivers advertise capabilities by populating `dri3_screen_info_rec`.
- Risks: Function-pointer ABI depends on `version` and non-NULL callbacks; mismatches degrade functionality or cause `BadImplementation`.
- Study notes: Feature progression is explicit: v1 (`open_client`), v2 (multi-fd/modifiers), v4 (syncobj import).

### `sources/graphics/xserver/dri3/dri3_priv.h`
- Purpose: Internal/private DRI3 declarations and per-screen private structure.
- Important symbols/configuration: `dri3_screen_priv_rec` (wrapped screen hooks, cached format/modifier table, `info` pointer), `dri3_dmabuf_format_rec`, `wrap/unwrap` macros, `dri3_screen_priv()` accessor.
- Dependencies: X server internals (`scrnintstr.h`, `dixstruct.h`, window/drawable types), RandR, public `dri3.h`.
- Integration role: Shared internal glue for request path and screen/backend path; exposes internal dispatch + helper prototypes.
- Risks: Wrap/unwrap macro pattern is sensitive to correct lifecycle ordering; cache ownership of modifier arrays requires careful memory hygiene.
- Study notes: Declares internal DDX-facing helpers (`dri3_open`, pixmap/fd conversion, modifier query, syncobj import) used by request handlers.

### `sources/graphics/xserver/dri3/dri3_request.c`
- Purpose: DRI3 protocol request/byte-swapped request implementation and dispatch tables.
- Important symbols/configuration: `proc_dri3_vector[]`, `sproc_dri3_vector[]`, handlers for version negotiation, open, pixmap/buffer import-export, fence fd bridging, modifiers queries, syncobj import/free.
- Dependencies: Sync extension (`syncsrv.h`, `syncsdk.h`), XACE, RandR provider APIs, protocol version constants, DRM format modifier constants.
- Integration role: Client-facing boundary translating X11 DRI3 protocol calls into backend hooks in `dri3_screen.c`/DDX.
- Risks: Local-client-only guard (`if (!client->local) return BadMatch`) blocks remote clients by design; FD handling paths must stay leak-safe; API evolution handled through negotiated minor versions so capability checks are critical.
- Study notes: Version reply is capped by weakest capability across both `screenInfo.screens` and `screenInfo.gpuscreens`; DRI3 1.4 exposure requires syncobj path support.

### `sources/graphics/xserver/dri3/dri3_screen.c`
- Purpose: Backend adapter layer invoking driver-provided `dri3_screen_info_rec` hooks; format/modifier caching; syncobj resource import.
- Important symbols/configuration: `dri3_open()`, `dri3_pixmap_from_fds()`, `dri3_fds_from_pixmap()`, `dri3_fd_from_pixmap()`, `cache_formats_and_modifiers()`, `dri3_get_supported_modifiers()`, `dri3_import_syncobj()`.
- Dependencies: DRI3 private/public structs, sync/misync headers, RandR, `drm_fourcc.h`, `unistd.h` for fd close.
- Integration role: Central compatibility shim between protocol handlers and varying driver capability levels (legacy single-fd vs multi-plane/modifier paths).
- Risks: In `dri3_fd_from_pixmap()`, `*size = size[0];` appears suspicious/self-referential and likely incorrect (uses output pointer as input), indicating potential size-report bug. Cache path may retain partial per-format modifier data when `get_modifiers` fails for individual formats.
- Study notes: Modifier query returns two sets: screen-global cached modifiers and optional drawable-specific subset from driver hook.

### `sources/graphics/xserver/dri3/meson.build`
- Purpose: Build/install wiring for DRI3 server component.
- Important symbols/configuration: `srcs_dri3` (`dri3.c`, `dri3_request.c`, `dri3_screen.c`), `build_dri3` conditional static library `libxserver_dri3`, deps `[common_dep, libdrm_dep]`, `build_xorg` header install to `xorgsdkdir`.
- Dependencies: Meson options/variables defined at higher build scope (`build_dri3`, `build_xorg`, `inc`, deps).
- Integration role: Makes DRI3 a conditional static sub-library used by xserver build; exports public header for SDK consumers when building Xorg.
- Risks: If `build_dri3` disabled, DRI3 code excluded entirely; consumers relying on DRI3 ABI must align with build options.
- Study notes: Only `dri3.h` is exported; `dri3_priv.h` remains internal, matching API boundary intent.

