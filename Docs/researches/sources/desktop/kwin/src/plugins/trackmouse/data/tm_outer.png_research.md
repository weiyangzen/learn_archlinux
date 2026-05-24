# Research: sources/desktop/kwin/src/plugins/trackmouse/data/tm_outer.png

Source group: `group-011413-b3fe38be8d70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/trackmouse/data/tm_inner.png`

### Purpose
Inner arc texture for KWin’s `trackmouse` visual effect. It is the smaller ring rendered around the cursor and counter-rotated to create motion contrast.

### Important symbols / configuration
- Loaded via `RotatingArcsItem` in `trackmouse.cpp`:
  - `QStandardPaths::locate(..., "kwin-wayland/tm_inner.png")`
  - Stored in `m_innerArcItem` (`ImageItem`)
- Transform behavior:
  - `RotatingArcsItem::rotate(qreal angle)` applies `rotate(-2 * angle)` to inner arc.
- Asset properties:
  - PNG, `56x56`, `8-bit gray+alpha`, non-interlaced.
- Install path configured by:
  - `install(FILES data/tm_inner.png ... DESTINATION ${KDE_INSTALL_DATADIR}/kwin-wayland)` in `CMakeLists.txt`.

### Dependencies
- Runtime: Qt image loading (`QImage`), KWin scene graph (`ImageItem`), `QStandardPaths` data lookup.
- Build/deploy: CMake install rule to `kwin-wayland` data dir.

### Integration role
`TrackMouseEffect` creates `RotatingArcsItem` when activated; this file is one of two required textures. It is centered on cursor by negative half-width/height offset and updated each paint cycle through rotation.

### Risks
- Missing/uninstalled file causes `RotatingArcsItem` constructor early return (`f[0].isEmpty() || f[1].isEmpty()`), so visual indicator fails.
- No explicit `QImage::isNull()` check after load; corrupted file could produce invalid rendering behavior silently.
- Fixed pixel size may look small on very high-DPI setups if no device-pixel-ratio-aware alternative is provided.

### Study notes
- Inner/outer pairing is hard-coded and path-based, not embedded in resources (`.qrc`).
- Motion design relies on differential angular speed (`-2x` inner vs `+1x` outer) rather than animation frames.

---

## FILE: `sources/desktop/kwin/src/plugins/trackmouse/data/tm_outer.png`

### Purpose
Outer arc texture for KWin’s `trackmouse` effect. It is the larger ring drawn around the cursor and rotated in the primary direction.

### Important symbols / configuration
- Loaded via `RotatingArcsItem` in `trackmouse.cpp`:
  - `QStandardPaths::locate(..., "kwin-wayland/tm_outer.png")`
  - Stored in `m_outerArcItem` (`ImageItem`)
- Transform behavior:
  - `RotatingArcsItem::rotate(qreal angle)` applies `rotate(angle)` to outer arc.
- Asset properties:
  - PNG, `80x80`, `8-bit gray+alpha`, non-interlaced.
- Install path configured by:
  - `install(FILES ... data/tm_outer.png DESTINATION ${KDE_INSTALL_DATADIR}/kwin-wayland)`.

### Dependencies
- Runtime: same Qt/KWin loading and scene dependencies as inner texture.
- Build/deploy: installation into generic data location consumed by `QStandardPaths::GenericDataLocation`.

### Integration role
Acts as the main visible tracking ring. Combined with `tm_inner.png`, it forms the two-layer rotating cursor locator shown when `TrackMouseEffect` is active (modifier-activated or shortcut-activated states).

### Risks
- Any packaging mismatch between install destination and runtime lookup string (`kwin-wayland/`) breaks discovery.
- Asset replacement with different dimensions changes visual balance and centering assumptions.
- Gray+alpha format implies color is effect-neutral; if theme-colored behavior is desired, current pipeline does not expose tint logic here.

### Study notes
- This file is intentionally larger than `tm_inner.png` (80 vs 56 px), producing concentric depth.
- Effect animation is time-driven (`QTime`) in `postPaintScreen()`, so texture quality directly impacts perceived smoothness during continuous transform.

