# Research: sources/graphics/xserver/hw/vfb/InitOutput.c

Source group: `group-022367-0e9c384c0574`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/vfb/.gitignore`
- **Purpose:** Ignores the built `Xvfb` binary in this directory.
- **Important symbols/config:** Single entry `Xvfb`.
- **Dependencies:** Tied to local build output naming from Meson (`executable('Xvfb', ...)`).
- **Integration role:** Keeps generated server binary out of VCS during local/repo builds.
- **Risks:** If build artifact name changes, stale ignore rule may stop matching.
- **Study notes:** Minimal but confirms this directory is both source and local build target context.

## `sources/graphics/xserver/hw/vfb/InitInput.c`
- **Purpose:** DDX input bootstrap for Xvfb; wires keyboard/mouse devices and input event queue.
- **Important symbols/config:**
  - `ProcessInputEvents()` delegates to `mieqProcessInputEvents()`.
  - `vfbKeybdProc()` and `vfbMouseProc()` implement `DEVICE_INIT/ON/OFF/CLOSE`.
  - Mouse config: `NBUTTONS=13`, `NAXES=2`, XI button/axis labels via `XIGetKnownProperty(...)`.
  - `InitInput()` adds devices (`AddInputDevice`), assigns XI class/name, initializes `mieq`.
  - `CloseInput()` calls `mieqFini()`.
  - `DDXRingBell()` is a no-op.
- **Dependencies:** DIX/MI input stack (`inputstr.h`, `mipointer.h`, `xserver-properties.h`, `exevents.h`, `extinit.h`), XI property atoms, server client globals.
- **Integration role:** Provides the virtual server’s baseline input devices so core/XI clients see a keyboard and pointer even without hardware.
- **Risks:**
  - No bell behavior (`DDXRingBell` empty) may surprise tests expecting audible/observable bell side effects.
  - Fixed 13-button map may not reflect all synthetic input expectations.
  - No custom keymap passed to `InitKeyboardDeviceStruct`, so behavior depends on higher-level defaults.
- **Study notes:** Good file to trace DDX lifecycle entrypoints (`InitInput`, `ProcessInputEvents`, `CloseInput`) and how Xvfb emulates devices with minimal policy.

## `sources/graphics/xserver/hw/vfb/InitOutput.c`
- **Purpose:** Core Xvfb output/screen initialization: framebuffer allocation, pixmap formats, colormap/XWD backing, RandR objects, and screen registration.
- **Important symbols/config:**
  - Defaults: `1280x1024x24`, `blackPixel=0`, `whitePixel=1`, `lineBias=0`, `1 CRTC`.
  - `vfbScreenInfo` holds geometry/depth, framebuffer pointers, XWD metadata, CRTC list, and backend-specific handles (`mmap_fd`, `shmid`).
  - Memory backends via `fbMemType`: normal heap, shared memory (`-shmem`), mmap file (`-fbdir`).
  - Argument parser `ddxProcessArgument()` handles: `-screen`, `-pixdepths`, `+/-render`, `-blackpixel`, `-whitepixel`, `-linebias`, `-fbdir`, `-shmem`, `-crtcs`.
  - RandR path: `vfbRandRInit()`, `vfbRRCrtcSet()`, `vfbRRScreenSetSize()`, `vfbRROutputValidateMode()`.
  - XWD handling: `vfbWriteXWDFileHeader()`, `vfbInstallColormap()`, `vfbStoreColors()`, byte-swap helpers (`swapcopy16/32`, `needswap`).
  - Screen bootstrap: `vfbScreenInit()` plus global `InitOutput()` (formats + `AddScreen` loop).
- **Dependencies:** Xorg internals (`fb`, `mi`, `dix`, `randr`, `glx_extinit`, colormap/gc/screen structs), optional platform features (`HAVE_MMAP`, `HAS_SHM`, `WIN32`, `__APPLE__`), XWD format structs.
- **Integration role:** This is the DDX output backbone for Xvfb, bridging command-line configuration to actual in-memory virtual screens and extension plumbing (RENDER, GLX vendor init, RandR).
- **Risks:**
  - Global `needswap` is shared state; multi-screen/endian-related paths rely on careful sequencing.
  - Resource cleanup in `freeScreenInfo()` depends on selected backend; partial init failures could leave artifacts (mmap file, shm segment/attach state).
  - `-screen` parsing allows many screens up to protocol limit; memory growth can be large.
  - RandR sizing updates (`vfbRRScreenSetSize`) adjust screen dimensions but do not reallocate framebuffer here; behavior depends on wider server assumptions.
- **Study notes:** Key file for understanding how Xvfb exposes framebuffer snapshots (XWD layout), why pixmap depths differ from screen depth, and how minimal virtual RandR outputs are synthesized.

## `sources/graphics/xserver/hw/vfb/meson.build`
- **Purpose:** Build/install definition for Xvfb target and man page.
- **Important symbols/config:**
  - `srcs` includes `InitInput.c`, `InitOutput.c`, and shared MI init files.
  - Produces executable `Xvfb`.
  - Links with `libxserver_main`, `libxserver_fb`, core `libxserver`, XKB/XI stubs, GLX libs (`libxserver_glx`, `libglxvnd`).
  - Installs generated man page from `man/Xvfb.man` as `Xvfb.1`.
- **Dependencies:** Meson targets/variables from parent build (`inc`, `common_dep`, `manpage_config`, library targets).
- **Integration role:** Declares this DDX as a first-class server binary in the xserver build graph, including docs installation.
- **Risks:** Build coupling is high; missing optional GLX/related targets can break Xvfb link step depending on overall configuration.
- **Study notes:** Useful map from source-level DDX code to final binary composition and install artifacts.

