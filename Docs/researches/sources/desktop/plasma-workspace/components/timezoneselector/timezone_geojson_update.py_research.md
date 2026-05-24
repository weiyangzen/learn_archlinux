# Research: sources/desktop/plasma-workspace/components/timezoneselector/timezone_geojson_update.py

Source group: `group-012504-0121af20aa82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/components/timezoneselector/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/timezoneselector/CMakeLists.txt)
- **Purpose:** Builds and packages the `org.kde.plasma.workspace.timezoneselector` QML module (`timezoneplugin`) plus its data assets.
- **Important symbols/config:** `ecm_add_qml_module`, `ecm_target_qml_sources`, `ecm_finalize_qml_module`, `install(... timezones.json ...)`, `qt_add_resources(... offline_tiles/)`.
- **Dependencies:** QML deps `org.kde.kirigami`, `org.kde.kirigamiaddons.formcard`; link deps `Qt6::Quick`, `Qt6::Qml`, `KF6::ConfigCore`.
- **Integration role:** Connects C++ helper (`timezoneutils.*`) with QML (`TimezoneSelector.qml`, `GeoJsonDelegate.qml`), installs GeoJSON to shared data dir, embeds offline tile assets into Qt resources.
- **Risks:** `timezones.json` is installed to filesystem while tiles are embedded in qrc; runtime path assumptions must stay aligned with QML loader behavior.

### [sources/desktop/plasma-workspace/components/timezoneselector/GeoJsonDelegate.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/timezoneselector/GeoJsonDelegate.qml)
- **Purpose:** Renders GeoJSON features on a map and handles hover/selection-driven highlighting and camera movement.
- **Important symbols/config:** `DelegateChooser` on role `"type"` with `DelegateChoice` for `Polygon`, `MultiPolygon`, `FeatureCollection`; helper funcs `centerOf`, `suggestedZoomOf`, `animateZoomLevel`; opacity states (`selectedOpacity`, `hoveredOpacity`, `defaultOpacity`).
- **Dependencies:** QtQuick, QtLocation/QtPositioning, `Qt.labs.qmlmodels`; depends on external IDs/properties from parent context (`root`, `view`, `zoomLevelAnimation`).
- **Integration role:** Acts as delegate for `MapItemView` fed by `GeoJsonData`; updates `root.selectedTimeZone` and `root.hoveredTimeZone`, and triggers map center/zoom when selected timezone changes.
- **Risks:** Tight implicit coupling to parent QML IDs; bounding-rect/zoom math can misbehave on degenerate geometry; repeated rect calculations may be expensive on large data.
- **Study notes:** Verify behavior for features with unusual geometry or missing `tzid`, and confirm map zoom heuristic around antimeridian-edge cases.

### [sources/desktop/plasma-workspace/components/timezoneselector/README](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/timezoneselector/README)
- **Purpose:** Documents provenance and regeneration workflow for `timezones.json` and `offline_tiles`.
- **Important symbols/config:** Source dataset `timezone-boundary-builder` release asset `timezones.geojson.zip`; simplification via `mapshaper`; tile derivation from OpenStreetMap vector tile converted to SVG and split with `tiles_split.py`.
- **Dependencies:** External data/services and tools (`mapshaper`, conversion tooling, upstream URLs).
- **Integration role:** Explains why data files in this component exist and how maintainers refresh them.
- **Risks:** External URL/toolchain drift can break regeneration; simplification/compression tradeoff may reduce geographic accuracy.

### [sources/desktop/plasma-workspace/components/timezoneselector/TimezoneSelector.qml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/timezoneselector/TimezoneSelector.qml)
- **Purpose:** Main timezone picker UI component (desktop map + mobile combo-only flow) exposing `selectedTimeZone`.
- **Important symbols/config:** `selectedTimeZone`, `hoveredTimeZone`, `GeoJsonData.sourceUrl` via `StandardPaths`, `availableTimeZones` from `Workspace.TimeZoneUtils.availableTimeZoneIds()`, `areasByRegion`/`regionsModel`, `understandable`/`technical`/`split`.
- **Dependencies:** Qt Quick/Controls/Layout, QtLocation/QtPositioning, Kirigami + KirigamiAddons, custom module `org.kde.plasma.workspace.timezoneselector`.
- **Integration role:** Bridges system timezone IDs, GeoJSON map overlays, and region/location comboboxes; enforces offline map provider config and map interaction controls.
- **Risks:** Relies on timezone ID format containing `/`; split/convert logic is string-based and locale-agnostic; known Qt map bugs are worked around with animations (fragile if upstream behavior changes); map data coverage mismatch handled only via warning.
- **Study notes:** Check sync paths between combo boxes and map selection, especially when selected timezone is absent from `timezones.json`.

### [sources/desktop/plasma-workspace/components/timezoneselector/tiles_split.py](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/timezoneselector/tiles_split.py)
- **Purpose:** Converts a world SVG into OSM-style 256x256 PNG tiles for zoom levels.
- **Important symbols/config:** `TILE_SIZE=256`, naming format `osm_100-l-1-<z>-<x>-<y>.png`, args `--min-zoom/--max-zoom/--outdir/--overwrite`.
- **Dependencies:** `cairosvg`, `Pillow` (`PIL.Image`), filesystem.
- **Integration role:** Produces `offline_tiles/` assets later bundled via `qt_add_resources`.
- **Risks:** Full-image render per zoom can be memory/CPU heavy; overwrite check uses only one sample tile and may miss partial/corrupt tile sets.
- **Study notes:** Validate expected naming scheme against Qt OSM offline provider requirements before regenerating tiles.

### [sources/desktop/plasma-workspace/components/timezoneselector/timezone_geojson_update.py](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/timezoneselector/timezone_geojson_update.py)
- **Purpose:** Automates fetching latest timezone boundaries and simplifying them into `timezones.json`.
- **Important symbols/config:** GitHub API `releases/latest`, asset name `timezones.geojson.zip`, `mapshaper ... -simplify 0.2% keep-shapes -o timezones.json`, expected extracted file `combined.json`.
- **Dependencies:** Python `requests`, `zipfile`, `subprocess`, external CLI `mapshaper`, network access.
- **Integration role:** Maintenance script to refresh runtime GeoJSON used by `GeoJsonData`.
- **Risks:** If `mapshaper` is missing, script warns but continues; no timeout/retry/auth handling for GitHub API; assumes fixed upstream filename/layout; `extractall` trusts archive contents.
- **Study notes:** Add explicit failure exits and parameterization if this script is used in CI/release automation.

### [sources/desktop/plasma-workspace/components/timezoneselector/timezoneutils.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/timezoneselector/timezoneutils.cpp)
- **Purpose:** Implements QML-callable access to system timezone IDs.
- **Important symbols/config:** `TimeZoneUtils::availableTimeZoneIds()` delegates to `QTimeZone::availableTimeZoneIds()`.
- **Dependencies:** Qt Core timezone database (`QTimeZone`), QObject/QML glue.
- **Integration role:** Supplies canonical system timezone list to QML (`TimezoneSelector.qml`) for combobox models.
- **Risks:** None obvious in logic; behavior depends on platform timezone database completeness.

### [sources/desktop/plasma-workspace/components/timezoneselector/timezoneutils.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/timezoneselector/timezoneutils.h)
- **Purpose:** Declares QML singleton utility exposing timezone IDs.
- **Important symbols/config:** `QML_ELEMENT`, `QML_SINGLETON`, `Q_INVOKABLE QList<QByteArray> availableTimeZoneIds() const`.
- **Dependencies:** Qt QML registration (`qqmlregistration.h`), QObject.
- **Integration role:** Makes `Workspace.TimeZoneUtils` available from QML module namespace.
- **Risks:** API shape (`QByteArray` list) depends on QML type conversion; callers should treat IDs as opaque canonical strings.

