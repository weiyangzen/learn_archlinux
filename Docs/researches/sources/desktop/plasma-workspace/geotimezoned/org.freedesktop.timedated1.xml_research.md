# Research: sources/desktop/plasma-workspace/geotimezoned/org.freedesktop.timedated1.xml

Source group: `group-012540-1160016658d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/geotimezoned/CMakeLists.txt`
- **Purpose**: Builds and registers the `geotimezoned` KDED plugin; wires DBus interface codegen, config codegen, logging category, and link deps.
- **Important symbols/config**:
  - `TRANSLATION_DOMAIN="kded_geotimezoned"` for i18n extraction/runtime lookup.
  - `qt_add_dbus_interface(... org.freedesktop.timedated1.xml timedated_interface)` generates typed DBus wrapper used in C++.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/kded")` makes this a runtime-loadable KDED module.
  - `kconfig_target_kcfg_file(... geotimezonedstate.kcfg ... GeotimezonedState)` generates state access class.
  - Logging category: `org.kde.plasma.geotimezoned` / `GEOTIMEZONED_DEBUG`.
- **Dependencies**: Qt DBus/Network + KF6 DBusAddons, ConfigGui, CoreAddons, I18n, NetworkManagerQt.
- **Integration role**: Central build glue between plugin metadata, generated sources, KDE runtime loading, and system/network APIs.
- **Risks**: Build/runtime breakage if generated artifacts names drift (`timedated_interface`, `GeotimezonedState`) or if install namespace changes.
- **Study notes**: Check generated files and plugin install path when debugging load or DBus wrapper issues.

### `sources/desktop/plasma-workspace/geotimezoned/Messages.sh`
- **Purpose**: Translation template extraction for `.cpp` strings.
- **Important symbols/config**: `XGETTEXT *.cpp -o $podir/kded_geotimezoned.pot`.
- **Dependencies**: KDE l10n tooling environment (`$XGETTEXT`, `$podir`).
- **Integration role**: Feeds localized strings (OSD/error text) into translation pipeline.
- **Risks**: Only scans `*.cpp`; translatable strings elsewhere would be missed.
- **Study notes**: Confirm translation domain in CMake and POT filename stay aligned.

### `sources/desktop/plasma-workspace/geotimezoned/geotimezoned.json`
- **Purpose**: KPlugin metadata (name/description + translations) for the KDED module.
- **Important symbols/config**: `KPlugin.Name`, `KPlugin.Description`, many locale variants.
- **Dependencies**: KDE plugin loader expects this JSON via `K_PLUGIN_CLASS_WITH_JSON`.
- **Integration role**: User-visible identity in KDE plugin/module UI and metadata discovery.
- **Risks**: Metadata drift (name/description mismatch with behavior), translation quality inconsistencies.
- **Study notes**: No behavior here; purely descriptive but required for plugin registration.

### `sources/desktop/plasma-workspace/geotimezoned/geotimezoned.json.license`
- **Purpose**: SPDX sidecar license declaration for JSON metadata.
- **Important symbols/config**: `CC0-1.0`, no copyright claimant.
- **Dependencies**: SPDX tooling/compliance workflows.
- **Integration role**: Keeps non-code artifact licensing explicit.
- **Risks**: Low technical risk; compliance risk if omitted/inconsistent.
- **Study notes**: Standard KDE licensing hygiene file.

### `sources/desktop/plasma-workspace/geotimezoned/geotimezonedstate.kcfg`
- **Purpose**: Defines persisted plugin state schema.
- **Important symbols/config**:
  - Config file: `geotimezonedstaterc` (`stateConfig="true"`).
  - Group `Network`, entry `LastConnectionUuid` (`String`).
- **Dependencies**: KConfigXT code generation (`GeotimezonedState` class).
- **Integration role**: Stores last network UUID used for successful timezone update; supports throttling/recheck logic.
- **Risks**: Schema/key changes can silently reset behavior; only one state field so behavior coupling is tight.
- **Study notes**: Read with `shouldCheckTimeZone()` and successful `setGeoTimeZone()` path.

### `sources/desktop/plasma-workspace/geotimezoned/geotimezonemodule.cpp`
- **Purpose**: Full runtime logic for location-based timezone updates in KDED.
- **Important symbols/config**:
  - Plugin entry: `K_PLUGIN_CLASS_WITH_JSON(KdedGeoTimeZonePlugin, "geotimezoned.json")`.
  - Endpoint: `https://geoip.kde.org/v1/timezone`.
  - Timedate DBus target: `org.freedesktop.timedate1` at `/org/freedesktop/timedate1`.
  - Public DBus method: `refresh()` (`org.kde.geotimezoned` interface from header).
  - Timers:
    - `m_delayCheckTimer`: randomized 60–300s delay to spread requests.
    - `m_graceTimer`: suppresses same-connection checks for `<25h`.
- **Dependencies**:
  - NetworkManagerQt signals/state: connectivity, metered, primary connection, VPN detection.
  - Qt Network + JSON parsing.
  - System bus timedated interface (`timezone`, `SetTimezone`).
  - Session bus OSD service `org.kde.plasmashell` `/org/kde/osdService`.
- **Integration role**:
  - Watches network state changes.
  - Decides eligibility (`shouldCheckTimeZone()`).
  - Fetches timezone from KDE GeoIP service.
  - Applies timezone through timedated (possibly interactive polkit auth).
  - Persists successful connection UUID and emits OSD feedback.
  - Supports explicit DBus-triggered refresh with delayed reply/error propagation.
- **Risks**:
  - External service dependency (`geoip.kde.org`) and JSON contract (`time_zone` key).
  - Potential unsolicited polkit prompt (`interactive=true`).
  - Timezone correctness impacted by VPN/proxy edge cases (VPN explicitly skipped).
  - No retry/backoff strategy beyond future signal-triggered checks.
  - DBus pending-refresh state is single-slot (`m_pendingRefresh`): concurrent manual refresh requests are rejected.
- **Study notes**:
  - Security posture is intentional: HSTS enabled, redirect policy constrained.
  - Cache bypass forced (`AlwaysNetwork`) for freshness.
  - Good place to inspect for behavior changes: `shouldCheckTimeZone()`, `refresh()` callback, `setGeoTimeZone()` completion path.

### `sources/desktop/plasma-workspace/geotimezoned/geotimezonemodule.h`
- **Purpose**: Class contract for KDED geotimezone module and DBus exposure.
- **Important symbols/config**:
  - Class: `KdedGeoTimeZonePlugin : KDEDModule, QDBusContext`.
  - DBus interface tag: `Q_CLASSINFO("D-Bus Interface", "org.kde.geotimezoned")`.
  - Scriptable method: `Q_SCRIPTABLE void refresh();`.
  - Key members: `m_nam`, `m_graceTimer`, `m_state`, `m_delayCheckTimer`, `m_pendingRefresh`.
- **Dependencies**: KDE daemon module base, Qt DBus/network/timer primitives, generated `GeotimezonedState`.
- **Integration role**: Defines stateful orchestration surface consumed by KDED and DBus callers.
- **Risks**: Single pending DBus message model limits concurrency; lifetime/thread assumptions rely on Qt event loop semantics.
- **Study notes**: Header maps cleanly to cpp flow; no hidden public API beyond `refresh()`.

### `sources/desktop/plasma-workspace/geotimezoned/org.freedesktop.timedated1.xml`
- **Purpose**: Minimal DBus introspection spec used for generated typed client.
- **Important symbols/config**:
  - Interface `org.freedesktop.timedate1`.
  - Property `Timezone` (read string).
  - Method `SetTimezone(timezone: s, interactive: b)`.
- **Dependencies**: `qt_add_dbus_interface` consumes this XML.
- **Integration role**: Compile-time contract for timedated calls in plugin logic.
- **Risks**: Partial interface (intentionally omitted rest) is fine unless future code needs additional methods/properties.
- **Study notes**: Keep in sync with actual timedated contract assumptions used in `setGeoTimeZone()`.

