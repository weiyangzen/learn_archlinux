# Research: sources/graphics/xserver/hw/kdrive/ephyr/ephyr_glamor_xv.c

Source group: `group-022364-660857617493`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/.gitignore`
- **Purpose:** Excludes the built `Xephyr` binary from version control.
- **Important symbols/configuration:** Single entry `Xephyr`.
- **Dependencies:** None.
- **Integration role:** Keeps build artifacts out of diffs in this subdir.
- **Risks:** If output binary name changes, ignore rule may go stale.
- **Study notes:** Minimal housekeeping file; no runtime impact.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/README`
- **Purpose:** High-level description and usage guide for Xephyr as a nested kdrive X server.
- **Important symbols/configuration:** Runtime flags like `-screen`, `-parent`, `-host-cursor`; debug toggle via `SIGUSR1`; `XEPHYR_PAUSE` env var.
- **Dependencies:** Assumes host X server and tools like `xrandr`.
- **Integration role:** Documents operational model and known limitations.
- **Risks:** Caveats are old (2004-era) and may not fully match current code paths.
- **Study notes:** Clarifies key design distinction: Xephyr is a real X server using host window as framebuffer, not an X proxy like Xnest.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyr.c`
- **Purpose:** Core Xephyr DDX implementation: screen/card init, framebuffer mapping, RandR resize/rotate, damage-based repaint, and host event translation to kdrive input events.
- **Important symbols/configuration:** `EphyrWantGrayScale`, `EphyrWantResize`, `EphyrWantNoHostGrab`, `ephyrNoXV`, `ephyr_glamor`, `ephyrRandr`; key entry points include `ephyrScreenInitialize`, `ephyrMapFramebuffer`, `ephyrRandRSetConfig`, `ephyrXcbProcessEvents`.
- **Dependencies:** kdrive (`Kd*` APIs), Damage, RandR, XKB, XCB event structs, optional GLAMOR/XV paths, `hostx_*` host backend.
- **Integration role:** Central glue between X server core/kdrive and host X window transport.
- **Risks:** Several handlers assume `screen_from_window()` success and dereference immediately; modifier/grab logic is stateful and subtle; button-mask hack comments indicate potential mismatch for higher mouse buttons.
- **Study notes:** Two repaint modes are important: shadow framebuffer for rotated/reflected screens vs damage-region copy for normal orientation; block handler queues queued-host-event processing.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyr.h`
- **Purpose:** Shared types/prototypes for Xephyr modules.
- **Important symbols/configuration:** `EphyrPriv`, `EphyrScrPriv`, `EphyrFakexaPriv`; external drivers `EphyrMouseDriver`, `EphyrKeyboardDriver`; glamor/XV hooks.
- **Dependencies:** kdrive headers, hostx API, EXA, Damage, optional RandR.
- **Integration role:** Contract surface across `ephyr.c`, `hostx.c`, cursor/video/glamor modules.
- **Risks:** `EphyrScrPriv` is a dense cross-module state bucket; ownership/lifetime bugs are easy if callers diverge.
- **Study notes:** Good map for where each subsystem plugs in (draw, cursor, video, glamor).

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyr_draw.c`
- **Purpose:** “Fake EXA” acceleration backend that routes EXA ops to software fb routines for correctness/testing.
- **Important symbols/configuration:** `EphyrFakexaPriv`, `ephyrPrepare*`/`ephyrDone*`, `ephyrComposite`, `ephyrUploadToScreen`, `ephyrDownloadFromScreen`; odd alignments (`24`) and offscreen sizing via `ephyrBufferHeight`.
- **Dependencies:** EXA core, fb/fbpict compositing functions, kdrive screen private data.
- **Integration role:** Optional accel mode selected by `-fakexa`; helps exercise EXA pathways without real hardware acceleration.
- **Risks:** Pointer patching of `devPrivate.ptr` is fragile if access discipline is broken; sync tracking is intentionally coarse.
- **Study notes:** Useful reference for EXA call flow and required driver callbacks.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyr_glamor.c`
- **Purpose:** EGL/GL setup and present path for glamor-backed Xephyr rendering.
- **Important symbols/configuration:** global toggles `ephyr_glamor_gles2`, `ephyr_glamor_skip_present`; per-screen `struct ephyr_glamor`; key funcs `ephyr_glamor_connect`, `ephyr_glamor_screen_init`, `ephyr_glamor_damage_redisplay`.
- **Dependencies:** EGL, OpenGL/GLES, epoxy, pixman regions, glamor context helpers, XCB.
- **Integration role:** Provides glamor screen context and blits glamor-rendered texture to host window.
- **Risks:** Static global `edpy` and comments acknowledge multi-head/display design limitations; EGL/X11 fallback path uses dynamic symbol lookup and can fail at runtime.
- **Study notes:** Present path is full-texture draw + `eglSwapBuffers`; `skip_present` is a deliberate headless test optimization.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyr_glamor.h`
- **Purpose:** Public interface for Xephyr glamor helper layer.
- **Important symbols/configuration:** `ephyr_glamor_connect`, `ephyr_glamor_set_texture`, screen init/fini, and `GLAMOR`-guarded no-op fallbacks.
- **Dependencies:** XCB, pixman region forward declarations, build-time `GLAMOR`.
- **Integration role:** Keeps call sites clean regardless of glamor build enablement.
- **Risks:** Header includes `dix-config.h` directly; portability depends on build system providing config header.
- **Study notes:** No-op inline stubs preserve compileability in non-glamor builds.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyr_glamor_xv.c`
- **Purpose:** XVideo adaptor implementation on top of glamor textured video helpers.
- **Important symbols/configuration:** adaptor setup in `ephyr_glamor_xv_init`; static format list (15/16/24 truecolor); fixed encoding max 2048x2048; `nPorts = 16`.
- **Dependencies:** kdrive XV (`kxv`), glamor XV internals, Xv/fourcc definitions.
- **Integration role:** Activated when both glamor and XV are built; supplies `PutImage`, attr, and size hooks.
- **Risks:** Hardcoded max dimensions and port count may not match hardware capabilities.
- **Study notes:** Mostly thin wrappers into `glamor_xv_*` functions.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyrcursor.c`
- **Purpose:** Host-side cursor realization/installation for Xephyr, including ARGB cursor path.
- **Important symbols/configuration:** per-cursor private `ephyrCursorRec`; `ephyrRealizeCoreCursor`, `ephyrRealizeARGBCursor`, `can_argb_cursor`, `EphyrPointerSpriteFuncs`.
- **Dependencies:** XCB core + render + renderutil, mi pointer sprite APIs, hostx connection/window.
- **Integration role:** Optional cursor backend used when host cursor mode is enabled.
- **Risks:** ARGB support depends on Render version >= 0.5; frequent cursor changes imply host resource churn (pixmaps/pictures/cursors).
- **Study notes:** Chooses ARGB vs core bitmap cursor at realize time based on cursor data and host capability.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyrinit.c`
- **Purpose:** Xephyr process entry and DDX lifecycle wiring: argument parsing, device registration, card/screen setup, and `KdCardFuncs` table.
- **Important symbols/configuration:** `ddxProcessArgument` handles `-screen`, `-output`, `-glamor`, `-fakexa`, `-noxv`, `-no-host-grab`, etc.; `ephyrFuncs` function-pointer table.
- **Dependencies:** kdrive init/input APIs, hostx options, glamor/glx hooks.
- **Integration role:** Central startup policy and feature selection layer.
- **Risks:** Option interactions are nontrivial (`-parent` with `-screen`, default screen fallback, fullscreen/output behavior); behavior depends heavily on global flags.
- **Study notes:** Accel backend is selected by swapping `ephyrFuncs.init/enable/disable/finiAccel` callbacks at argument parse time.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyrlog.h`
- **Purpose:** Logging and guard macros for Xephyr.
- **Important symbols/configuration:** `EPHYR_LOG`, `EPHYR_LOG_ERROR`, `EPHYR_RETURN_IF_FAIL`, `EPHYR_RETURN_VAL_IF_FAIL`; compile-time `DEBUG` gates.
- **Dependencies:** X server logging (`LogMessageVerb`), `os.h`.
- **Integration role:** Uniform diagnostics and lightweight assertions across modules.
- **Risks:** In non-DEBUG builds, some logs compile out entirely; behavior visibility changes by build type.
- **Study notes:** Error/info levels are explicit (`3`/`4`) and reused widely.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/ephyrvideo.c`
- **Purpose:** Non-glamor XVideo bridge that mirrors host XV adaptors/ports/attributes into Xephyr and forwards image/video ops to host.
- **Important symbols/configuration:** `EphyrXVPriv`, `EphyrPortPriv`, adaptor translators (`translate_*`), runtime ops (`ephyrPutImage`, `ephyrReputImage`, `ephyrSetPortAttribute`).
- **Dependencies:** XCB XV extension, kdrive XV (`KdXVScreenInit`), atom APIs, hostx connection/window state.
- **Integration role:** Enables XV passthrough when `build_xv` and not disabled by `-noxv`.
- **Risks:** Complex manual allocation/lifetime across adaptors/ports/images; static/shared `xv_priv` and `s_base_port_id` imply global state; mixed error handling (some validation failures logged but not fatal).
- **Study notes:** Key design is translation + forwarding, with local caching of last image for `ReputImage`.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/hostx.c`
- **Purpose:** Host X backend: connection/window creation, SHM image transport, painting, keymap import, event retrieval, and helper APIs for peer windows/geometry/visuals.
- **Important symbols/configuration:** global `HostX` state; `hostx_init`, `hostx_screen_init`, `hostx_paint_rect`, `hostx_get_event`; flags for fullscreen, SW cursor, SHM, damage-debug (`SIGUSR1` + `XEPHYR_PAUSE`).
- **Dependencies:** XCB core + extensions (SHM, RANDR, SHAPE, XKB, XV, optional GLX/epoxy/glamor), SysV SHM / `mmap`, kdrive/X server internals.
- **Integration role:** Fundamental transport layer used by nearly all Xephyr modules.
- **Risks:** Heavy global mutable state limits multi-display correctness; many hard exits on host capability failures; depth-conversion paint path is CPU-expensive and format-fragile.
- **Study notes:** `hostx_screen_init` is the key allocation pivot (SHM vs malloc, depth-match vs converted buffer, map/configure behavior).

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/hostx.h`
- **Purpose:** Public API/types for host backend services.
- **Important symbols/configuration:** host geometry/visual/window structs; API for display selection, screen/window ops, framebuffer/present, event polling, keymap loading.
- **Dependencies:** X11/XCB types, `ephyr.h`.
- **Integration role:** Interface boundary between core Xephyr logic and host transport implementation.
- **Risks:** Broad API surface with many global-side-effect calls can obscure ordering requirements.
- **Study notes:** Useful checklist of host services consumed elsewhere.

## FILE: `sources/graphics/xserver/hw/kdrive/ephyr/meson.build`
- **Purpose:** Build definition for Xephyr executable and manpage.
- **Important symbols/configuration:** base `srcs`; conditional additions for `build_glamor` and `build_xv`; dependency sets (`xcb-*`, `epoxy`, `xcb-glx`, `xcb-xv`); link targets (`libxserver_*`, `kdrive`, `libglxvnd`).
- **Dependencies:** Meson options `build_glamor`/`build_xv` control feature compilation.
- **Integration role:** Encodes feature matrix and links Xephyr against required X server sub-libraries.
- **Risks:** Feature-conditional source/dependency coupling can drift (missing source when option enabled, or stale dep when disabled).
- **Study notes:** Good place to verify which modules are compiled for a given build profile.

