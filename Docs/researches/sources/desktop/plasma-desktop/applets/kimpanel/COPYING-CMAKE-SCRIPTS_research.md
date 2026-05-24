# Research: sources/desktop/plasma-desktop/applets/kimpanel/COPYING-CMAKE-SCRIPTS

Source group: `group-011745-bd39bb723a0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/CMakeLists.txt`
- **Purpose:** Build definition for the Kimpanel Plasma applet and DBus adaptor generation.
- **Important symbols/configuration:**
  - `add_subdirectory(backend)` pulls backend-specific code from sibling dir.
  - `qt_add_dbus_adaptor(...)` generates adaptor sources from `org.kde.impanel.xml` bound to `PanelAgent`.
  - `plasma_add_applet(org.kde.plasma.kimpanel ...)` registers QML + C++ applet target.
  - `KIMPANEL_LIBEXEC_DIR` compile definition injects runtime libexec path.
- **Dependencies:** Qt `Gui/Qml/DBus`, Plasma CMake macros, generated DBus adaptor code.
- **Integration role:** Central build wiring between UI (`qml/*`), controller (`kimpanel*`), screen helper, config (`main.xml`), and DBus interface.
- **Risks:** Missing/changed backend subdir or DBus XML breaks generation; compile-time path macro may become stale if install layout changes.
- **Study notes:** Track how `backend` is consumed at runtime; generated `impaneladaptor.*` is key for DBus ABI alignment.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/COPYING-CMAKE-SCRIPTS`
- **Purpose:** BSD-3-Clause-style license text for CMake scripts.
- **Important symbols/configuration:** Redistribution conditions and warranty disclaimer.
- **Dependencies:** Legal metadata only.
- **Integration role:** Clarifies licensing scope for build-system scripts (separate from GPL applet code).
- **Risks:** Mixing script-license and code-license assumptions during redistribution.
- **Study notes:** Keep licensing provenance distinct when reusing build snippets.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/Messages.sh`
- **Purpose:** Extract translatable strings from QML/JS into `.pot`.
- **Important symbols/configuration:** Uses `$XGETTEXT` over `find . -name *.qml -o -name *.js`; outputs `plasma_applet_org.kde.plasma.kimpanel.pot`; removes `rc.cpp`.
- **Dependencies:** KDE translation tooling (`XGETTEXT`, `podir` env), shell utilities.
- **Integration role:** i18n pipeline hook for UI text localization.
- **Risks:** `find` expression precedence can be subtle; depends on environment variables being set by build infra.
- **Study notes:** Validate extraction coverage when adding new file types or nested paths.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/README`
- **Purpose:** Legacy quickstart for build/run and backend requirement hint.
- **Important symbols/configuration:** Mentions `cmakekde`, standalone launch via `kimpanel`, and SCIM/IBus backend dependency.
- **Dependencies:** External IM framework backends (SCIM/IBus).
- **Integration role:** Developer/operator orientation, not runtime logic.
- **Risks:** Instructions appear outdated (`cmakekde` era); may mislead on current Plasma 6 build flow.
- **Study notes:** Cross-check against modern KDE build docs before following.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/kimpanel.cpp`
- **Purpose:** QML-facing state/controller object that mirrors DBus-driven IM panel state and forwards user actions to `PanelAgent`.
- **Important symbols/configuration:**
  - Constructor wires many `PanelAgent` signals to local update slots/signals.
  - State fields: aux/preedit text, caret, lookup table entries/cursor/layout, spot rect, properties.
  - Q_INVOKABLE handlers delegate actions (`selectCandidate`, paging, `triggerProperty`, etc.) to agent.
- **Dependencies:** `PanelAgent`, Qt object/signals model, `KimpanelProperty`/`KimpanelLookupTable`.
- **Integration role:** Bridge between DBus transport layer and QML presentation; emits coarse `...Changed()` notifications.
- **Risks:** Text attributes are currently ignored in UI state (`Q_UNUSED(attrList)`); `updateProperty` linear search by `"key"` in QVariantMaps may be fragile/perf-limited at scale; frequent full-table rebuilds.
- **Study notes:** If styling/candidate highlighting is needed, extend model to retain `TextAttribute`.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/kimpanel.h`
- **Purpose:** Public QObject/QML API for Kimpanel state and actions.
- **Important symbols/configuration:**
  - `QML_ELEMENT` exposes class to QML.
  - `Q_PROPERTY` surface includes visibility flags, text/caret, lookup metadata, properties list.
  - Slots correspond to DBus event handlers; signals notify QML bindings.
- **Dependencies:** Qt meta-object/QML registration, `kimpanelagent.h` types.
- **Integration role:** Contract between C++ backend and QML widgets (`main.qml`, menus, candidate list UI).
- **Risks:** Multiple properties share same notify signal (e.g., `preeditTextChanged` for text/caret/visible), which can cause extra binding reevaluations; `QVariantList m_props` weakly typed.
- **Study notes:** Consider strongly typed model for properties if menu complexity grows.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/kimpanelagent.cpp`
- **Purpose:** DBus transport/adapter implementing impanel service endpoint and consuming input-method broadcast signals.
- **Important symbols/configuration:**
  - Opens dedicated session-bus connection per instance (`kimpanel_bus_%N`).
  - Registers `/org/kde/impanel` object + service `org.kde.impanel`.
  - Connects incoming IM signals from interface `org.kde.kimpanel.inputmethod`.
  - Serialization helpers: `String2AttrList`, `String2Property`, `Args2LookupTable`.
  - Service tracking via `QDBusServiceWatcher` and `m_currentService`.
- **Dependencies:** Qt DBus, generated adaptors (`impaneladaptor.h`), shared type structs.
- **Integration role:** Core protocol bridge between external IM engine(s) and applet-local state model (`Kimpanel`).
- **Risks:** String parsing uses colon/semicolon delimiters without escaping support; asserts on lookup list size equality only in debug; service name collision possible if multiple panels claim `org.kde.impanel`.
- **Study notes:** Protocol robustness depends on producer formatting discipline; validate behavior with malformed DBus payloads.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/kimpanelagent.h`
- **Purpose:** Interface for PanelAgent DBus bridge class.
- **Important symbols/configuration:**
  - Inherits `QObject` + `QDBusContext`.
  - Declares outgoing control signals (`Configure`, `SelectCandidate`, etc.) and incoming update signals.
  - Declares DBus-exposed slots including `SetSpotRect`/`SetLookupTable` (impanel2 methods).
- **Dependencies:** Qt DBus types, kimpanel shared type header, forward-declared adaptors/watcher.
- **Integration role:** Defines event contract used by both generated DBus adaptor and `Kimpanel`.
- **Risks:** API has many loosely-coupled string-based payload entry points; easy to desync with XML contract if signatures change.
- **Study notes:** Keep this header and `org.kde.impanel.xml` synchronized as protocol source-of-truth pair.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/kimpanelagenttype.h`
- **Purpose:** Shared data structures for text attributes, IM properties, and lookup tables.
- **Important symbols/configuration:**
  - `TextAttribute` enum/types for decoration/foreground/background spans.
  - `KimpanelProperty` with `toMap()` for QML-friendly transport.
  - `KimpanelLookupTable::Entry` and pagination flags.
- **Dependencies:** Qt containers/variant.
- **Integration role:** Canonical in-process schema between DBus parser and QML-facing model.
- **Risks:** `toMap()` introduces string-key reliance and runtime typing; no validation constraints on indices/ranges.
- **Study notes:** If protocol evolves, add explicit versioning or conversion helpers here.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/main.xml`
- **Purpose:** KConfigXT schema for applet appearance settings.
- **Important symbols/configuration:**
  - Group `Appearance`.
  - Entries: `vertical_lookup_table`, `use_default_font`, `font`, `hiddenList`, `scaleIconsToFit`.
- **Dependencies:** KDE KConfigXT generation/runtime.
- **Integration role:** Declarative config backing likely consumed by QML/C++ (consumers not shown in this chunk).
- **Risks:** Type spelling uses both `Bool` and `bool` (usually accepted but stylistically inconsistent); no defaults for some complex values beyond empty.
- **Study notes:** Track where generated config class is used to verify dead/active options.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/metadata.json`
- **Purpose:** Plasma plugin metadata, localization strings, discoverability, and compatibility declaration.
- **Important symbols/configuration:**
  - Plugin ID implied by build target: `org.kde.plasma.kimpanel`.
  - Category `Language`, icon `draw-freehand`, enabled by default.
  - `X-Plasma-API-Minimum-Version: 6.0`.
  - Extensive localized `Name`, `Description`, `Keywords`.
- **Dependencies:** Plasma plugin loader and KPlugin metadata parser.
- **Integration role:** Determines how applet appears in Plasma widget explorer and compatibility gating.
- **Risks:** Metadata drift (name/license/URL) can misrepresent module; localization keys require maintenance parity.
- **Study notes:** Good reference for product-facing identity and support URL routing.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/org.kde.impanel.xml`
- **Purpose:** DBus introspection spec for impanel and impanel2 interfaces.
- **Important symbols/configuration:**
  - `org.kde.impanel`: control signals (`MovePreeditCaret`, `SelectCandidate`, paging, lifecycle/config).
  - `org.kde.impanel2`: `SetSpotRect`, `SetLookupTable` methods + `PanelCreated2`/`PanelRegistered`.
- **Dependencies:** Qt DBus adaptor codegen (`qt_add_dbus_adaptor`), protocol consumers/producers.
- **Integration role:** ABI contract for communication with IM engines.
- **Risks:** Signal/method signature mismatch vs C++ slots/signals breaks runtime interoperability; no explicit versioning.
- **Study notes:** Treat as protocol authority; update cautiously with compatibility plan.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/screen.cpp`
- **Purpose:** Utility for mapping a point to closest screen geometry and DPI context.
- **Important symbols/configuration:**
  - `pointToRect` Manhattan-like outside-distance metric.
  - `screenForPoint` chooses nearest `QScreen` by `availableGeometry` scaled by `devicePixelRatio`.
  - Exposes geometry and DPR lookup for arbitrary point.
- **Dependencies:** `QGuiApplication`, `QScreen`.
- **Integration role:** Supports positioning panel/popups near input cursor across multi-monitor/high-DPI setups.
- **Risks:** Geometry scaling by DPR may be wrong depending on Qt coordinate space expectations (logical vs physical pixels), potentially causing placement offsets.
- **Study notes:** Verify with mixed-DPI multi-monitor scenarios; coordinate system assumptions are critical.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/screen.h`
- **Purpose:** QML-exposed wrapper for screen utility methods.
- **Important symbols/configuration:** `QML_ELEMENT`, invokables `geometryForPoint` and `devicePixelRatioForPoint`.
- **Dependencies:** Qt QObject/QML registration.
- **Integration role:** Lets QML side query monitor context without duplicating C++ screen logic.
- **Risks:** Thin API surface means callers must pass consistent coordinate space; no explicit validation/error signaling.
- **Study notes:** Pair with caller-side coordinate provenance checks (cursor, spot rect, global position units).

