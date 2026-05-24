# Research: sources/desktop/plasma-desktop/kcms/mouse/backends/CMakeLists.txt

Source group: `group-011893-8355bc92dee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/mouse/backends/CMakeLists.txt`

### Purpose
Build-time wiring for mouse KCM backend sources and libraries, selecting backend implementations based on feature flags (Wayland/KWin vs X11/libinput).

### Important symbols / configuration
- `BUILD_KCM_MOUSE_KWIN_WAYLAND`: Enables Wayland/KWin backend compilation.
- `BUILD_KCM_MOUSE_X11`: Enables X11/libinput backend compilation.
- `target_sources(kcm_mouse ...)`: Conditionally injects backend source files into the `kcm_mouse` target.
- `target_link_libraries(kcm_mouse ...)`: Conditionally links backend-specific dependencies.

### Backend-specific composition
- Wayland path adds:
  - `kwin_wl/kwin_wl_backend.cpp`
  - `kwin_wl/kwin_wl_device.cpp`
- Wayland links:
  - `Qt::DBus` (`PUBLIC`)
  - `kwindevices` (`PRIVATE`)

- X11 path adds:
  - `x11/x11_libinput_backend.cpp`
  - `x11/x11_libinput_dummydevice.cpp`
  - `x11/libinput_settings.cpp`
- X11 links (`PUBLIC`):
  - `PkgConfig::XORGLIBINPUT`
  - `X11::X11`, `X11::Xi`, `X11::Xcursor`
  - `Qt::GuiPrivate`

### Dependencies and integration role
- Acts as the backend selection junction for `kcm_mouse`.
- Exposes several backend libs as `PUBLIC`, so transitive consumers of `kcm_mouse` may inherit these link requirements.
- Bridges platform stack differences:
  - Wayland uses KWin device stack + DBus.
  - X11 uses Xorg/libinput/Xcursor/XInput stack.

### Risks / maintenance concerns
- Dual-flag enablement could compile/link both backend sets into one target; behavior depends on runtime selection elsewhere (not shown).
- Heavy `PUBLIC` linkage (especially `Qt::GuiPrivate`) may increase ABI fragility/transitive coupling.
- Dependency availability mismatch across build environments can break one backend while the other works.
- `kwindevices` marked `PRIVATE` may hide needed symbols if headers expose related types (needs verification in source/headers).

### Study notes
- Trace where `BUILD_KCM_MOUSE_KWIN_WAYLAND` and `BUILD_KCM_MOUSE_X11` are defined (top-level CMake/options) to understand default matrix.
- Verify runtime backend dispatch logic in `kcm_mouse` sources to confirm how simultaneous compilation is handled.
- Check why X11 deps are `PUBLIC` rather than `PRIVATE`; confirm if required by exported headers or can be tightened.

