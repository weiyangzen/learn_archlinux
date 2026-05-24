# Research: sources/graphics/xserver/hw/xwayland/man/Xwayland.man

Source group: `group-022493-0ec98411bffc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xwayland/man/Xwayland.man`

**Purpose**
- Man page for `Xwayland(1)`: documents Xwayland as an X server + Wayland client proxy for legacy X11 apps on Wayland.
- Describes startup modes (default rootless via compositor; optional rootful for testing) and runtime flags beyond generic `Xserver` options.

**Important symbols / configuration surface**
- Build/doc macros: `@xorgversion@`, `@miscmansuffix@`.
- Core mode flag: `-rootless` (integration mode) vs rootful behavior flags.
- Rootful/windowing controls: `-decorate`, `-fullscreen`, `-geometry WxH`, `-hidpi`, `-output name`, `-host-grab`.
- Rendering path: `-glamor [gl|es|off]` and `-shm` (mutually exclusive).
- Socket/plumbing with compositor: `-listenfd fd` (preferred), deprecated `-listen fd`, `-wm fd`, `-initfd fd`.
- Input/selection behavior: `-clipboard`, `-noTouchPointerEmulation`, `-nokeymap`, `-enable-ei-portal`.
- Compatibility/feature toggles: `-force-xrandr-emulation`, `-version`.
- Environment vars: `WAYLAND_DISPLAY`, `XWAYLAND_NO_GLAMOR`.

**Dependencies and protocol assumptions**
- Relies on a Wayland compositor for launch/integration; rootless requires compositor to also act as X window manager.
- Optional features depend on build/runtime support:
  - `-decorate` requires libdecor build support.
  - `-enable-ei-portal` requires EI/OEFFIS build support and compositor portal support.
  - `-host-grab` requires compositor protocols for shortcut inhibition + pointer lock/confinement.
- References external tooling/docs: `Xserver`, `X`, `wayland-info` (for output names).

**Integration role**
- This file is operator-facing contract for how compositors and users should invoke Xwayland.
- Clarifies FD-passing interface used by compositor-managed startup (`-listenfd`, `-wm`, `-initfd`) and expected behavior differences between rootless/rootful.

**Risks / caveats**
- Many flags are no-op unless matching compositor/build capabilities exist; misconfiguration can silently degrade behavior.
- Several options are explicitly incompatible (`-rootless` with multiple rootful flags; `-glamor` with `-shm`).
- Deprecated option (`-listen`) still documented; consumers should migrate to `-listenfd`.
- Minor doc quality risk: typo/wording issues (e.g., “This options…”, OEFFIS mention) may confuse feature validation.

**Study notes**
- Treat this as authoritative CLI behavior spec when reviewing startup scripts/systemd units/compositor launch code.
- For debugging rendering/input issues, first map observed behavior to: mode (`-rootless` vs rootful), rendering backend (`-glamor`/`-shm`), and compositor protocol support.
- For integration tests, include matrix coverage of incompatible flag pairs and feature-gated options.

