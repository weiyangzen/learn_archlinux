# Research: sources/desktop/kwin/src/plugins/trackmouse/trackmouseconfig.kcfgc

Source group: `group-011412-198e940870cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/CMakeLists.txt`
- **Purpose:** Builds the `trackmouse` built-in KWin effect, installs effect image assets, and conditionally builds its KCM config module.
- **Important symbols/configuration:**
  - Installs `data/tm_inner.png` and `data/tm_outer.png` to `${KDE_INSTALL_DATADIR}/kwin-wayland`.
  - Effect sources: `main.cpp`, `trackmouse.cpp`, plus generated KConfig code via `trackmouseconfig.kcfgc`.
  - `kwin_add_builtin_effect(trackmouse ...)` registers effect target.
  - `KWIN_BUILD_KCMS` gate controls config UI module build.
- **Dependencies:** `kwin`, `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`; config side also uses `KF6::KCMUtils`, `KF6::CoreAddons`, `KF6::XmlGui`, `KWinEffectsInterface`.
- **Integration role:** Connects runtime effect + optional settings UI into KWin plugin build graph.
- **Risks:** Asset install path must match runtime lookup path; mismatch breaks visuals.
- **Study notes:** Keep action/config naming aligned across effect and KCM (`TrackMouse`, `kwin_trackmouse_config`).

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/main.cpp`
- **Purpose:** Minimal plugin entrypoint for effect factory registration.
- **Important symbols/configuration:** `KWIN_EFFECT_FACTORY(TrackMouseEffect, "metadata.json.stripped")`.
- **Dependencies:** `trackmouse.h`, KWin effect factory macro system, generated MOC.
- **Integration role:** Binds implementation class to metadata for KWin plugin loading.
- **Risks:** Wrong metadata filename or class mismatch prevents effect loading.
- **Study notes:** Logic is intentionally centralized in `trackmouse.cpp`.

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/metadata.json`
- **Purpose:** Declares plugin metadata (name, description, license, category, defaults, KCM link).
- **Important symbols/configuration:**
  - Category: `Accessibility`.
  - `EnabledByDefault: false`.
  - `X-KDE-ConfigModule: "kwin_trackmouse_config"`.
  - Extensive i18n for `Name` and `Description`.
- **Dependencies:** KPlugin metadata parser; KCM module ID must match built config module.
- **Integration role:** Drives discoverability in KWin effect UI and links settings page.
- **Risks:** Metadata/KCM ID drift breaks “Configure” integration.
- **Study notes:** This file is user-facing contract (UI text + module wiring), not behavior.

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/trackmouse.cpp`
- **Purpose:** Implements cursor-locator effect behavior, activation state machine, rendering item rotation, and shortcut wiring.
- **Important symbols/configuration:**
  - `RotatingArcsItem` loads `kwin-wayland/tm_outer.png` and `tm_inner.png` via `QStandardPaths`.
  - `TrackMouseEffect::m_state` enum: `ActivatedByModifiers`, `ActivatedByShortcut`, `Inactive`.
  - `reconfigure()` reads `TrackMouseConfig` modifier booleans and updates mouse event subscription.
  - `toggle()` handles global-shortcut activation transitions.
  - `slotMouseChanged()` activates/deactivates based on exact modifier match.
  - `postPaintScreen()` updates angle from time and rotates overlay arcs.
- **Dependencies:** KWin effect API (`Effect`, `EffectsHandler`, scene overlay item), `KGlobalAccel`, `KLocalizedString`, generated `TrackMouseConfig`.
- **Integration role:** Runtime core of feature; reacts to input and paints overlay in KWin scene.
- **Risks:**
  - If image files are missing, `RotatingArcsItem` leaves child pointers null, but `rotate()` dereferences them unconditionally (crash risk).
  - Modifier trigger uses strict equality (`modifiers == m_modifiers`), so extra pressed modifiers disable activation (potential UX brittleness).
- **Study notes:** Event subscription is optimized via `needMouseEvents()` to avoid unnecessary signal connections.

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/trackmouse.h`
- **Purpose:** Declares effect classes and public/slot interfaces.
- **Important symbols/configuration:**
  - `RotatingArcsItem : Item` with `rotate(qreal)`.
  - `TrackMouseEffect : Effect` with `postPaintScreen`, `reconfigure`, `isActive`, `toggle`, `slotMouseChanged`.
  - `Q_PROPERTY(Qt::KeyboardModifiers modifiers READ modifiers)`.
- **Dependencies:** `effect/effect.h`, `scene/item.h`, forward-declared `ImageItem`.
- **Integration role:** Defines ABI/API surface for plugin runtime class + overlay item.
- **Risks:** Pointer members (`m_outerArcItem`, `m_innerArcItem`) require null-safe use in implementation.
- **Study notes:** State + modifier model is compact and centers behavior in two slots.

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/trackmouse.kcfg`
- **Purpose:** Defines persistent configuration schema for modifier-based activation.
- **Important symbols/configuration:**
  - Group: `Effect-trackmouse`.
  - Entries: `Meta`, `Control`, `Alt`, `Shift` (`Bool`).
  - Defaults: `Meta=true`, `Control=true`, `Alt=false`, `Shift=false`.
- **Dependencies:** KDE KConfigXT generation pipeline (`trackmouseconfig.kcfgc`).
- **Integration role:** Backing config for runtime `reconfigure()` and KCM checkbox bindings.
- **Risks:** Default combo requires Ctrl+Meta; may conflict with desktop/global shortcuts.
- **Study notes:** No shortcut key stored here; shortcut is handled via `KGlobalAccel` action config.

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/trackmouse_config.cpp`
- **Purpose:** Implements KCM settings module for modifier checkboxes and global shortcut assignment.
- **Important symbols/configuration:**
  - `K_PLUGIN_CLASS(KWin::TrackMouseEffectConfig)` exports module.
  - Action key: `s_toggleTrackMouseActionName = "TrackMouse"` (must align with effect-side action objectName).
  - Uses `addConfig(TrackMouseConfig::self(), widget())` for KConfigXT auto-binding.
  - `save()` writes action settings and calls D-Bus `reconfigureEffect("trackmouse")`.
  - `shortcutChanged()` writes shortcut via `KGlobalAccel::setShortcut(..., NoAutoloading)`.
- **Dependencies:** KCModule/KCM utils, KActionCollection, KGlobalAccel, KWin effects D-Bus interface.
- **Integration role:** User configuration frontend; bridges UI edits to runtime effect reload.
- **Risks:** Hardcoded action name mismatch would silently desync runtime trigger and UI.
- **Study notes:** Clear separation: KConfigXT for modifiers, KGlobalAccel config for shortcut.

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/trackmouse_config.h`
- **Purpose:** Declares KCM class for trackmouse configuration.
- **Important symbols/configuration:** Overrides `save()`, `load()`, `defaults()`, plus `shortcutChanged`.
- **Dependencies:** `KCModule`, generated UI header `ui_trackmouse_config.h`, `KActionCollection`.
- **Integration role:** Interface contract for plugin-config module instantiated by KPlugin system.
- **Risks:** None apparent in header; correctness depends on implementation name/key consistency.
- **Study notes:** Minimal class, mostly glue between UI form and config systems.

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/trackmouse_config.ui`
- **Purpose:** Qt Designer form for effect settings.
- **Important symbols/configuration:**
  - `KKeySequenceWidget` named `shortcut`.
  - Checkboxes named `kcfg_Alt`, `kcfg_Control`, `kcfg_Shift`, `kcfg_Meta` for KConfigXT auto-binding.
  - Form labels: trigger section, shortcut, modifier keys.
- **Dependencies:** Qt Widgets, custom widget `KKeySequenceWidget`.
- **Integration role:** Visual layer consumed by `TrackMouseEffectConfig`.
- **Risks:** `kcfg_*` object names are binding-critical; renaming breaks automatic config wiring.
- **Study notes:** Layout is intentionally simple and compact; no advanced validation in UI layer.

### FILE: `sources/desktop/kwin/src/plugins/trackmouse/trackmouseconfig.kcfgc`
- **Purpose:** KConfigXT codegen directive for `trackmouse.kcfg`.
- **Important symbols/configuration:**
  - `ClassName=TrackMouseConfig`, `NameSpace=KWin`.
  - `Singleton=true`, `Mutators=true`.
- **Dependencies:** KDE KConfigXT generator invoked from CMake.
- **Integration role:** Produces typed config API used by runtime effect and KCM.
- **Risks:** Changing class/namespace settings requires synchronized include/use updates.
- **Study notes:** Central artifact connecting XML schema to C++ config accessors.

