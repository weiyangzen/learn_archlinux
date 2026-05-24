# Research: sources/desktop/plasma-desktop/runners/keys/plasma-runner-keys.json.license

Source group: `group-012391-e77f0bdd7991`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/runners/keys/CMakeLists.txt`
- **Purpose**: Builds and installs the `krunner_keys` plugin for KRunner.
- **Important symbols/config**:
  - `TRANSLATION_DOMAIN="plasma_runner_keys"` ties runtime i18n lookups to this catalog.
  - `kcoreaddons_add_plugin(krunner_keys ... INSTALL_NAMESPACE "kf6/krunner")` registers it as a KF6 runner plugin.
  - `target_link_libraries(...)` links DBus + KRunner + i18n + local shortcut model library.
- **Dependencies**: `Qt::DBus`, `KF6::I18n`, `KF6::Runner`, `kglobalaccelmodel`.
- **Integration role**: Build-system glue connecting this runner to Plasma/KRunner plugin discovery.
- **Risks**:
  - Install namespace mismatch would make plugin undiscoverable.
  - Missing `kglobalaccelmodel` linkage would break model-backed query/runtime behavior.
- **Study notes**: Verify where `kglobalaccelmodel` is defined and whether ABI boundaries are stable across Plasma/KF6 versions.

---

### `sources/desktop/plasma-desktop/runners/keys/Messages.sh`
- **Purpose**: Extracts translatable strings from local `*.cpp` files into `plasma_runner_keys.pot`.
- **Important symbols/config**:
  - Uses `$XGETTEXT` and writes to `$podir/plasma_runner_keys.pot`.
- **Dependencies**: Translation tooling environment (`XGETTEXT`, `podir`).
- **Integration role**: Localization pipeline entry for this runner.
- **Risks**:
  - Only scans `*.cpp`; strings in JSON metadata are handled elsewhere (KPlugin metadata i18n flow), not here.
  - Environment-variable dependency can fail silently in misconfigured i18n tooling.
- **Study notes**: Confirm repo-wide extraction scripts include plugin JSON localization handling.

---

### `sources/desktop/plasma-desktop/runners/keys/keysrunner.cpp`
- **Purpose**: Implements KRunner plugin logic to search global shortcuts and invoke selected actions via DBus.
- **Important symbols/config**:
  - DBus marshalling operators for `QKeySequence` (`operator<<`, `operator>>`) for signal payload compatibility.
  - `KeysRunner::init()`:
    - Creates `GlobalAccelModel` + `FilteredShortcutsModel`.
    - Disables launch-action display.
    - Loads shortcuts if model is valid.
    - Registers DBus metatypes and subscribes to `org.kde.KGlobalAccel.yourShortcutsChanged`.
  - `match(...)`:
    - Filters by query and emits `KRunner::QueryMatch` per action.
    - Skips self entries for `krunner` or `plasmashell` domain to avoid recursion/self-trigger noise.
    - Fallback order for shortcut display: active → default → custom.
  - `run(...)`:
    - Builds `/component/<sanitized>` DBus path.
    - Sanitizes non `[A-Za-z0-9_]` chars to `_`.
    - Calls `invokeShortcut` non-blocking.
  - `onPrepare()` reloads model when `m_needsUpdate` is set by shortcut-change signal.
- **Dependencies**:
  - Qt DBus (`QDBusConnection`, `QDBusMessage`, metatype registration).
  - KRunner + KLocalizedString.
  - Local models: `filteredmodel.h`, `globalaccelmodel.h`, `BaseModel` roles.
  - KGlobalAccel DBus service (`org.kde.kglobalaccel`).
- **Integration role**: Runtime bridge between KRunner query UX and KGlobalAccel action invocation.
- **Risks**:
  - DBus path sanitization may cause collisions for distinct component IDs that normalize to same underscore pattern.
  - Uses `char c = ch.unicode()` in sanitizer; non-ASCII truncation is intentional here (replaced), but signedness/cast style is brittle.
  - `QSet` iteration order is non-deterministic, so displayed shortcut order can vary.
  - `Q_ASSERT(data.length() == 2)` is debug-only; malformed match data in release could lead to invalid calls.
- **Study notes**:
  - Confirm expected DBus path mapping rules in KGlobalAccel service for edge-case component names.
  - Check `FilteredShortcutsModel` filtering semantics and sort stability for UX consistency.

---

### `sources/desktop/plasma-desktop/runners/keys/keysrunner.h`
- **Purpose**: Declares `KeysRunner` class implementing KRunner `AbstractRunner`.
- **Important symbols/config**:
  - Overrides: `init`, `match`, `run`.
  - Slot: `onShortcutsChanged(const QStringList&, const QList<QKeySequence>&)`.
  - Internal state:
    - `m_globalAccelModel`, `m_filteredModel`.
    - `m_needsUpdate` cache invalidation flag.
    - `m_isKRunner`, `m_isPlasmashell` domain guards.
- **Dependencies**: KRunner API and forward-declared model types.
- **Integration role**: Defines plugin contract and update lifecycle hooks used by KRunner runtime.
- **Risks**:
  - Raw pointer members rely on QObject parent ownership; safe here but worth checking constructor/init invariants.
  - Domain-flag behavior depends on `KLocalizedString::applicationDomain()` values at runtime.
- **Study notes**: Compare with other Plasma runners for consistency in `prepare`/reload patterns and self-filter logic.

---

### `sources/desktop/plasma-desktop/runners/keys/plasma-runner-keys.json`
- **Purpose**: KPlugin metadata for discovery, naming, icon, license, and localized UI strings.
- **Important symbols/config**:
  - `EnabledByDefault: true`.
  - `Name: "Global Shortcuts"`, `Description: "Find global shortcuts and perform their associated actions"`.
  - `Icon: "configure-shortcuts"`, `License: "GPL-2.0+"`.
  - Extensive locale map for `Name`/`Description` and author name localizations.
- **Dependencies**: KDE plugin metadata loader; translation infrastructure for JSON metadata keys.
- **Integration role**: Makes runner visible/configurable in plugin systems and user-facing UI.
- **Risks**:
  - Metadata/license string (`GPL-2.0+`) should stay aligned with source headers (`GPL-2.0-or-later`) to avoid compliance ambiguity.
  - Translation completeness/quality is external; stale entries can degrade UX.
- **Study notes**: Validate whether plugin ID/path conventions map to `K_PLUGIN_CLASS_WITH_JSON(..., "plasma-runner-keys.json")` expectations.

---

### `sources/desktop/plasma-desktop/runners/keys/plasma-runner-keys.json.license`
- **Purpose**: SPDX sidecar declaring licensing for the metadata JSON file.
- **Important symbols/config**:
  - `SPDX-License-Identifier: CC0-1.0`.
  - `SPDX-FileCopyrightText: None`.
- **Dependencies**: SPDX compliance tooling in KDE/release pipelines.
- **Integration role**: Keeps non-code metadata licensing explicit and machine-readable.
- **Risks**:
  - Potential confusion if readers assume plugin runtime license derives from this sidecar instead of JSON `KPlugin.License`/source headers.
- **Study notes**: Confirm repo policy for `.license` sidecars versus inline SPDX headers and ensure consistency.

