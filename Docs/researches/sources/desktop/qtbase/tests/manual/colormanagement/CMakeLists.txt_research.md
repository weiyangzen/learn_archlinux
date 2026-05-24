# Research: sources/desktop/qtbase/tests/manual/colormanagement/CMakeLists.txt

Source group: `group-017071-0f9f96d848c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/colormanagement/CMakeLists.txt`

**Purpose**
- Declares a Qt **manual test** target named `colormanagement` for interactive validation of color-space behavior.

**Important symbols/configuration**
- `qt_internal_add_manual_test(colormanagement ...)`
- `SOURCES`: `main.cpp`
- `LIBRARIES`: `Qt::Gui`, `Qt::GuiPrivate`
- `GUI`: marks this as a GUI/manual executable, not an automated unit test.

**Dependencies**
- Public GUI API: `Qt::Gui`
- Private/internal API usage enabled by `Qt::GuiPrivate` (needed because code touches QPA/private screen handling).

**Integration role**
- Lives under `tests/manual`, so it is intended for developer/operator visual checks (multi-screen/color profile scenarios), not CI pass/fail automation.

**Risks**
- Reliance on `Qt::GuiPrivate`/private APIs can break with internal refactors.
- Manual-test-only path means regressions may go unnoticed without human verification.

**Study notes**
- Compare with other color/graphics manual tests in `qtbase/tests/manual` to see expected conventions for private API usage and window setup.

---

### FILE: `sources/desktop/qtbase/tests/manual/colormanagement/main.cpp`

**Purpose**
- Demonstrates and contrasts three rendering paths:
  1. pass-through (color-space unaware),
  2. app-side color-managed transform to surface space,
  3. explicit window surface color space.
- Intended to visually inspect correctness across screen/profile changes.

**Important symbols/configuration**
- `assetColorSpace` (static): `QColorSpace::AdobeRgb` as source asset profile.
- `debugDescription(const QColorSpace&)`: uses `QDebug` streaming for readable color-space text.
- `TestWindow : QRasterWindow`
  - Constructor sets size, disables drop shadow, connects `QWindow::screenChanged` to `update()` to force repaint after screen move.
  - `bool colorManaged` toggles whether colors are transformed.
- `paintEvent` flow:
  - Reads `requestedFormat().colorSpace()`, actual `format().colorSpace()`, and platform screen color space via `screen()->handle()->colorSpace()`.
  - Chooses target color space (window format if valid, else screen fallback).
  - Builds transform: `assetColorSpace.transformationToColorSpace(targetColorSpace)`.
  - Warns if app is unmanaged but requested space implies non-identity transform.
  - Draws six color bars, optionally transformed.
  - Overlays diagnostic text for asset/window/screen spaces.
- `main` creates three windows:
  - default pass-through,
  - `colorManaged=true`,
  - explicit surface format via `format.setColorSpace(assetColorSpace)` + `setFormat`.

**Dependencies**
- Qt GUI stack: `QGuiApplication`, `QRasterWindow`, `QPainter`, `QColorSpace`, `QSurfaceFormat`.
- Private QPA dependency: `<qpa/qplatformscreen.h>` and `screen()->handle()->colorSpace()`.

**Integration role**
- Acts as a focused repro/inspection tool for platform color-management behavior and mismatch handling between asset, window surface, and display profiles.

**Risks**
- Uses private platform API (`QPlatformScreen`) that may change ABI/API.
- Potential null/invalid assumptions around `screen()`/`handle()` on edge platform states.
- Diagnostic text likely has a mistake: label `"Requested: %2"` is fed `windowColorSpace` instead of `requestedColorSpace` (requested value is not shown).
- Behavior is visually judged; no automated assertions.

**Study notes**
- Verify semantics of `requestedFormat()` vs `format()` across backends (Wayland/X11/macOS/Windows), since mismatch is central here.
- Test by moving windows between differently profiled displays to confirm `screenChanged` repaint logic and transform impact.


