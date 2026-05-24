# Research: sources/desktop/kwin/autotests/integration/fakes/org.kde.kdecoration3/fakedecoration_with_shadows.json

Source group: `group-010907-eac690ab9aba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/autotests/integration/fakes/org.kde.kdecoration3/CMakeLists.txt`

- **Purpose:** Builds a fake KDecoration plugin module used by KWin integration tests, specifically a decoration that provides shadow data.
- **Important symbols/config:** `add_library(fakedecoshadows MODULE ...)`; `PREFIX ""` (no `lib` prefix); `LIBRARY_OUTPUT_DIRECTORY` set to `${CMAKE_BINARY_DIR}/bin/fakes/org.kde.kdecoration3` so tests can discover/load it from the fake plugin tree.
- **Dependencies:** Public Qt deps (`Qt::Core`, `Qt::Gui`); private KDE deps (`KDecoration3::KDecoration`, `KF6::CoreAddons`).
- **Integration role:** Produces a runtime-loadable test plugin aligned with the metadata in the same folder; likely loaded by integration tests that exercise decoration/shadow behavior.
- **Risks:** Plugin discovery is path-sensitive; wrong output dir or prefix can silently break test loading. ABI/version mismatch in KDecoration3/KF6 would fail module load at runtime.
- **Study notes:** This target is intentionally a `MODULE` (plugin), not a linkable shared lib for app code.

### `sources/desktop/kwin/autotests/integration/fakes/org.kde.kdecoration3/fakedecoration_with_shadows.cpp`

- **Purpose:** Implements a minimal fake decoration plugin that sets a synthetic shadow with asymmetric padding/offset, for testing shadow-tile overlap logic.
- **Important symbols/config:** `FakeDecoWithShadows : KDecoration3::Decoration`; overridden `init()` constructs `KDecoration3::DecorationShadow`; constants `shadowSize=128`, `offsetTop=64`, `offsetLeft=48`; `setPadding(...)`, `setInnerShadowRect(...)`, `setShadow(...)`; empty `paint(...)`; `K_PLUGIN_FACTORY_WITH_JSON(...)` binds class to JSON metadata.
- **Dependencies:** Qt painting/image primitives (`QPainter`, `QImage`, `QMargins`, `QRect`), KDE plugin infra (`KPluginFactory`), KDecoration3 API (`Decoration`, `DecorationShadow`).
- **Integration role:** Runtime test fixture plugin: when loaded by KWin tests, it injects controlled shadow geometry independent of real themes/decorations.
- **Risks:** `paint()` is no-op, so unsuitable outside targeted shadow tests. Hardcoded geometry values may encode assumptions that become stale if compositor shadow handling changes. Any mismatch with JSON/plugin id breaks instantiation.
- **Study notes:** The shadow image is fully transparent; test value is in **geometry/padding/tiling metadata**, not visual pixels.

### `sources/desktop/kwin/autotests/integration/fakes/org.kde.kdecoration3/fakedecoration_with_shadows.json`

- **Purpose:** Plugin metadata for the fake decoration used in integration tests.
- **Important symbols/config:** `KPlugin.Id = "org.kde.test.fakedecowithshadows"`; `EnabledByDefault: false`; descriptive name/description; extra key `"org.kde.kdecoration2": { "blur": false }`.
- **Dependencies:** Consumed by KDE plugin loader (`K_PLUGIN_FACTORY_WITH_JSON` in C++); must stay consistent with built module placement and factory registration.
- **Integration role:** Declares discoverable plugin identity and behavior flags for test-time loading.
- **Risks:** Namespace/version key uses `org.kde.kdecoration2` while code uses KDecoration3 APIs; likely intentional compatibility metadata, but easy point of confusion during refactors.
- **Study notes:** `EnabledByDefault: false` indicates explicit test selection rather than automatic activation.

