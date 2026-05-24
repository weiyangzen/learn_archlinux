# Research: sources/desktop/plasma-workspace/libkmpris/kded/mprisservice.json.license

Source group: `group-012653-3b4fa3a6a7ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/libkmpris/kded/CMakeLists.txt`

**Purpose**  
Builds and installs the `mprisservice` KDED plugin for Plasma media-key handling.

**Important symbols/configuration**  
- `kcoreaddons_add_plugin(mprisservice ... INSTALL_NAMESPACE "kf6/kded")`: declares plugin target + KDED install namespace.
- Source list: `mprisservice.cpp`, `mprisservice.h`.
- `target_link_libraries(...)`: links Qt/KF runtime pieces plus internal `kmpris`.

**Dependencies**  
- Qt: `Qt::Core`
- KF6: `CoreAddons`, `DBusAddons`, `GlobalAccel`, `I18n`, `XmlGui`
- Internal: `kmpris` (likely provides MPRIS/player abstractions used by `Multiplexer`/`PlayerContainer`).

**Integration role**  
Connects this module into KDE plugin infrastructure so KDED can autoload and execute global media control behavior.

**Risks**  
- Missing/changed `kmpris` ABI will break build/runtime.
- Install namespace mismatch would prevent KDED discovery.

**Study notes**  
Track where `kmpris` target is defined to understand API surface used here.

---

## `sources/desktop/plasma-workspace/libkmpris/kded/mprisservice.cpp`

**Purpose**  
Implements a KDED background service that maps global media shortcuts to operations on the current active MPRIS player.

**Important symbols/configuration**  
- `K_PLUGIN_CLASS_WITH_JSON(MprisService, "mprisservice.json")`: plugin registration with metadata.
- Constructor:
  - stores `Multiplexer::self()` in `m_multiplexer`.
  - binds `m_activePlayer` to `m_multiplexer->activePlayer().value()` via `QBindable`.
  - calls `enableGlobalShortcuts()`.
- Slot handlers: `onPlayPause`, `onNext`, `onPrevious`, seek ±5s/±30s, `onStop`, `onPause`, `onPlay`, volume ±0.05.
- Guard pattern: each action checks `m_activePlayer` and capability flags (`canPlay`, `canSeek`, etc.) before invoking MPRIS-like methods.
- Shortcut registration:
  - Uses `KActionCollection` + `KGlobalAccel::setGlobalShortcut`.
  - Names include `playpausemedia`, `nextmedia`, `seekforwardmedia`, etc.
  - Some actions intentionally default to empty `QKeySequence()` (user-assignable only).

**Dependencies**  
- KDE frameworks: `KActionCollection`, `KGlobalAccel`, `KLocalizedString`, plugin factory macros.
- Internal classes: `Multiplexer`, `PlayerContainer`.
- Qt signals/slots and key enums (`Qt::Key_MediaPlay`, etc.).

**Integration role**  
Acts as the keyboard-control frontend over the shared `libkmpris` player-selection backend (`Multiplexer`). It is the always-on daemon path for media control when no widget/UI is open.

**Risks**  
- Active-player race/staleness: bound raw pointer (`PlayerContainer *`) depends on lifetime guarantees from multiplexer.
- Hardcoded seek increments (5s/30s) and volume step (0.05) may not suit all players/devices.
- Capability checks rely on accurate remote state; inconsistent MPRIS implementations may no-op unexpectedly.
- Global shortcut conflicts possible with other components/apps.

**Study notes**  
- Verify ownership/lifetime contract between `Multiplexer` and `PlayerContainer`.
- Check how `changeVolume(..., true)` interprets the boolean flag.
- Confirm whether shortcut defaults changed across Plasma versions or hardware key mappings.

---

## `sources/desktop/plasma-workspace/libkmpris/kded/mprisservice.h`

**Purpose**  
Declares `MprisService` KDED module API and state.

**Important symbols/configuration**  
- Class `MprisService : public KDEDModule`.
- Private slots mirror all media control actions.
- `enableGlobalShortcuts()` initializer.
- Members:
  - `std::shared_ptr<Multiplexer> m_multiplexer`
  - `Q_OBJECT_BINDABLE_PROPERTY_WITH_ARGS(... PlayerContainer* m_activePlayer, nullptr)`
  - `KActionCollection *const m_actionCollection`

**Dependencies**  
- Qt bindable property system (`QBindable` and macro-backed property storage).
- KDE daemon module API (`KDEDModule`).
- Forward declarations for internal media classes and action collection.

**Integration role**  
Defines the service boundary KDED loads, with bindable active-player state and shortcut wiring entrypoint.

**Risks**  
- Pointer-valued bindable property increases lifetime-safety sensitivity.
- Class interface is tightly coupled to specific media commands; extension requires header + implementation updates.

**Study notes**  
Inspect corresponding `Multiplexer` and `PlayerContainer` headers for nullability/lifetime semantics and thread affinity.

---

## `sources/desktop/plasma-workspace/libkmpris/kded/mprisservice.json`

**Purpose**  
KPlugin metadata for the KDED media controller module, including localization and autoload behavior.

**Important symbols/configuration**  
- `KPlugin.Name` / `KPlugin.Description` with extensive translations.
- `"X-KDE-Kded-autoload": true` ensures automatic daemon loading.

**Dependencies**  
- KDE plugin metadata loader and KDED autoload key support.
- Translation catalogs for localized metadata display.

**Integration role**  
Provides discoverability, human-readable naming, and automatic activation policy for the compiled plugin.

**Risks**  
- If metadata key names drift from expected KDE schema, plugin may load but present incorrectly (or fail autoload).
- Translation maintenance burden; inconsistencies are UX-quality risk rather than functional risk.

**Study notes**  
Confirm whether newer KDE metadata conventions deprecate any custom keys like `X-KDE-Kded-autoload`.

---

## `sources/desktop/plasma-workspace/libkmpris/kded/mprisservice.json.license`

**Purpose**  
Declares license metadata for the JSON file content.

**Important symbols/configuration**  
- `SPDX-License-Identifier: CC0-1.0`
- `SPDX-FileCopyrightText: none`

**Dependencies**  
- SPDX-aware tooling in KDE/release pipelines.

**Integration role**  
Ensures non-code metadata file has explicit legal status compatible with distribution/tooling requirements.

**Risks**  
- Minimal; mainly compliance/documentation correctness.

**Study notes**  
Keep in sync with project-wide SPDX policy for metadata files.

