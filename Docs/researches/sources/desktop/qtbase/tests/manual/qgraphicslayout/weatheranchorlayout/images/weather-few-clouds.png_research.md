# Research: sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/images/weather-few-clouds.png

Source group: `group-017236-11a9c7869f2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/images/5days.jpg`
- **Purpose**: Background/art panel used by `details` widget in `main.cpp` (`QPixmap(":/images/5days.jpg")`).
- **Important symbols/config**: Packaged in both `weatheranchorlayout.qrc` and CMake `weatheranchorlayout_resource_files`.
- **Dependencies**: Loaded via Qt resource system (`Q_INIT_RESOURCE(weatheranchorlayout)` + `:/images/...` path), rendered through custom `PixmapWidget`.
- **Integration role**: Anchored below `tabbar` and above layout bottom; effectively the lower-right details block texture.
- **Risks**: Name overlaps with `details.jpg` intent; easy to misread which file is active. JPEG scaling in `PixmapWidget::setGeometry` can blur.
- **Study notes**: JPEG, 202x113, JFIF 1.01, GIMP comment (`Created with GIMP`), DPI 72x72.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/images/details.jpg`
- **Purpose**: Resource asset included in build/package but not currently instantiated in `main.cpp`.
- **Important symbols/config**: Present in `.qrc` and CMake resource list.
- **Dependencies**: Only compile-time/resource dependency; no runtime reference found.
- **Integration role**: Likely intended alternative/details panel art, currently unused.
- **Risks**: Dead/unused resource increases ambiguity and maintenance drift (someone may edit wrong file).
- **Study notes**: JPEG, 202x113, JFIF 1.01, DPI 96x96.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/images/place.jpg`
- **Purpose**: Primary image for `PlaceWidget`, including custom reflected rendering effect.
- **Important symbols/config**: Used by `PlaceWidget(QPixmap(":/images/place.jpg"))`; reflection generated in `paint()` and resize scaling in `resizeEvent()`.
- **Dependencies**: Qt `QPainter`, `QLinearGradient`, `QPixmap` transform/flip.
- **Integration role**: Left-side focal image, vertically between title and bottom, with mirrored fade reflection.
- **Risks**: Heavy metadata/provenance (Exif/XMP) in test asset; not problematic functionally but noise for deterministic asset hygiene.
- **Study notes**: JPEG, 400x300, Exif shows SONY DSC-W80 source and GIMP edit metadata; contains XMP (`adobe/xap`).

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/images/tabbar.jpg`
- **Purpose**: Small tab-strip visual between title and details panel.
- **Important symbols/config**: `QPixmap(":/images/tabbar.jpg")`, preferred size ~70x24 in code.
- **Dependencies**: Resource load + `PixmapWidget`.
- **Integration role**: Horizontally centered to `details`; spacing anchors establish stacked title -> tabbar -> details flow.
- **Risks**: Very small JPEG (68x23) may artifact when scaled.
- **Study notes**: JPEG, 68x23, JFIF 1.01, DPI 180x180.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/images/title.jpg`
- **Purpose**: Top banner/header image.
- **Important symbols/config**: `QPixmap(":/images/title.jpg")`, preferred size 348x45.
- **Dependencies**: Resource system + `PixmapWidget`.
- **Integration role**: Anchored full width top bar; drives major horizontal anchors for layout.
- **Risks**: JPEG stretch/compression can reduce sharpness in banner text/edges.
- **Study notes**: JPEG, 350x46, JFIF 1.01, GIMP comment (`Created with GIMP`), DPI 72x72.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/weatheranchorlayout/images/weather-few-clouds.png`
- **Purpose**: Weather icon/illustration (`sunnyWeather` widget).
- **Important symbols/config**: Loaded as `QPixmap(":/images/weather-few-clouds.png")`; `setZValue(9999)` forces top layering.
- **Dependencies**: Resource system + `PixmapWidget`; alpha channel supported by PNG.
- **Integration role**: Positioned around center-right over other panels as a foreground visual accent.
- **Risks**: High Z-order hardcoded to `9999` can mask layout mistakes or overlap unexpectedly if scene evolves.
- **Study notes**: PNG RGBA, 128x97, has sRGB and PNG `tIME` chunk metadata.

