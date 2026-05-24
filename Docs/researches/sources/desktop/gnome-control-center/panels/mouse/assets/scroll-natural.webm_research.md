# Research: sources/desktop/gnome-control-center/panels/mouse/assets/scroll-natural.webm

Source group: `group-010043-68ba5d7cb9d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/mouse/assets/scroll-natural.webm`

### Purpose
Short instructional animation used by GNOME Control Center’s Mouse panel to illustrate **Natural** scroll direction (“scrolling moves the content”).

### Important symbols/configuration
- Container/codec: WebM (Matroska), VP9 video stream.
- Video properties: `384x256`, `30 fps`, `8.0s`, progressive, `yuv420p`.
- Embedded tags:
  - `SCENE=mouse scroll natural`
  - `FILE=/var/home/jimmac/.../mouse-touchpad-v3.blend` (source mockup/blend file path)
  - `DATE=2025/04/08 09:28:07`
  - Encoders: `Lavf61.7.100`, `Lavc61.19.101 libvpx-vp9`
  - `ALPHA_MODE=0` (no alpha channel)

### Dependencies
- Must be present in `mouse.gresource.xml` so it is compiled into GResource:
  - `assets/scroll-natural.webm` listed under `/org/gnome/control-center/mouse`.
- Referenced by UI blueprint resource path:
  - `alternative-illustration-resource: "/org/gnome/control-center/mouse/assets/scroll-natural.webm"` in `cc-mouse-panel.blp`.

### Integration role
- Paired with `scroll-traditional.webm` in the `CcSplitRow` for **Scroll Direction**.
- Used specifically as the **alternative** illustration when Natural mode is shown/selected.
- Delivered via GResource path, not filesystem path at runtime.

### Risks
- Missing/mismatched GResource entry would cause runtime illustration load failure.
- Binary media changes are hard to diff/review; regressions (quality/size/performance) can slip through.
- Embedded absolute source path (`/var/home/jimmac/...`) may be undesired metadata leakage in distributed artifacts.

### Study notes
- This is a UI asset, not executable logic; behavior is controlled by surrounding panel code/UI.
- If replacing/re-encoding, keep compatibility constraints (VP9/WebM, short loop-like duration, lightweight size, expected aspect/visual consistency with paired traditional asset).

