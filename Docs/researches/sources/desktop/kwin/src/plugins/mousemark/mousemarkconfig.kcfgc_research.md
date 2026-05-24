# Research: sources/desktop/kwin/src/plugins/mousemark/mousemarkconfig.kcfgc

Source group: `group-011362-64a782c62bed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/mousemark/CMakeLists.txt`
- **Purpose:** Build definition for the Mouse Mark KWin effect and its optional KCM config module.
- **Important symbols/config:**
  - `mousemark_SOURCES` includes `main.cpp`, `mousemark.cpp`, plus generated config code via `kconfig_add_kcfg_files(... mousemarkconfig.kcfgc)`.
  - `kwin_add_builtin_effect(mousemark ...)` registers it as a built-in effect.
  - Logging category generated via `ecm_qt_declare_logging_category` (`KWIN_MOUSEMARK`, `kwin_effect_mousemark`).
  - `if (KWIN_BUILD_KCMS)` gates building `kwin_mousemark_config`.
- **Dependencies:** `kwin`, `KF6::ConfigGui`, `KF6::GlobalAccel`, `KF6::I18n`; KCM adds `KF6::KCMUtils`, `CoreAddons`, `XmlGui`, `KWinEffectsInterface`.
- **Integration role:** Connects runtime effect, generated config skeleton, logging, and settings UI module into KWin build.
- **Risks:** KCM unavailable when `KWIN_BUILD_KCMS=OFF`; effect still works but no GUI settings module.
- **Study notes:** Good map of plugin boundaries (runtime effect vs config module).

### FILE: `sources/desktop/kwin/src/plugins/mousemark/main.cpp`
- **Purpose:** Effect plugin entrypoint/factory declaration.
- **Important symbols/config:** `KWIN_EFFECT_FACTORY(MouseMarkEffect, "metadata.json.stripped")`.
- **Dependencies:** `mousemark.h`, KWin effect factory macros, generated moc.
- **Integration role:** Binds `MouseMarkEffect` class to plugin metadata for KWin effect loading.
- **Risks:** Metadata filename mismatch would break loading; otherwise minimal.
- **Study notes:** Thin bootstrap file; all behavior lives in `mousemark.cpp`.

### FILE: `sources/desktop/kwin/src/plugins/mousemark/metadata.json`
- **Purpose:** Plugin metadata, localization strings, default enablement, and config module linkage.
- **Important symbols/config:**
  - `EnabledByDefault: false`.
  - `Category: "Appearance"`, `License: "GPL"`.
  - `X-KDE-ConfigModule: "kwin_mousemark_config"`.
  - Extensive translated `Name[...]` and `Description[...]`.
- **Dependencies:** KDE plugin metadata system; KCM target name must exist when KCMs are built.
- **Integration role:** Governs discoverability in effect lists and links runtime effect to settings UI.
- **Risks:** If KCM target missing/renamed, settings link can break; translation drift possible.
- **Study notes:** Functional contract is short: keyboard-activated desktop drawing effect, off by default.

### FILE: `sources/desktop/kwin/src/plugins/mousemark/mousemark.cpp`
- **Purpose:** Core runtime logic: input handling, state machine, mark storage, and rendering.
- **Important symbols/config:**
  - `MouseMarkEffect::State { NONE, FREEHAND, ARROW }`.
  - `marks` (finished strokes) vs `drawings` (in-progress per channel).
  - Channels: mouse on `0`, touch on `id + 1`.
  - `reconfigure()` reads `MouseMarkConfig` (line width, color, modifier sets).
  - Global shortcuts:
    - `Shift+Meta+F11` clear all.
    - `Shift+Meta+F12` clear last.
  - Rendering path:
    - OpenGL: line strips via `GLVertexBuffer`.
    - Fallback `QPainter` path.
  - `createArrow()` builds arrow polyline with fixed 50px head arms.
- **Dependencies:** KWin effect APIs (`EffectsHandler`, repaint, render target/viewport), OpenGL utilities, Qt input/painting, `KGlobalAccel`, `KLocalizedString`, generated `MouseMarkConfig`.
- **Integration role:** Hooks into KWin mouse/touch events and compositing pipeline; draws overlay marks and exposes effect activity state.
- **Risks:**
  - Modifier matching is exact equality; extra held modifiers disable drawing.
  - `screenLockingChanged()` repaints but does not clear stored marks; marks persist across lock/unlock.
  - `createArrow()` uses fixed geometry (not DPI/width adaptive).
  - `static int width_2` and `nullPoint()` appear unused (maintenance noise).
  - `addRepaintFull()` used often (arrow updates/clear), potentially heavier repaint behavior.
- **Study notes:** State transitions deliberately flush/segment strokes when mode changes, preserving continuity semantics.

### FILE: `sources/desktop/kwin/src/plugins/mousemark/mousemark.h`
- **Purpose:** Public/private class contract for the effect.
- **Important symbols/config:**
  - Inherits `Effect`; overrides `reconfigure`, `paintScreen`, `isActive`, touch handlers, chain position.
  - Qt properties: `width`, `color`, `modifiers` (free-draw modifiers).
  - Slots: `clear`, `clearLast`, `slotMouseChanged`, `screenLockingChanged`.
  - Storage: `QList<Mark> marks`, `QMap<qint32, Mark> drawings`, `QSet<qint32> touchPoints`.
- **Dependencies:** KWin effect base and GL utils; Qt object system.
- **Integration role:** Defines effect interface KWin uses and internal data model for ongoing/finished drawings.
- **Risks:** `state` is declared but relies on constructor/reconfigure flow for meaningful use; correctness depends on event ordering.
- **Study notes:** Header comments explain touch consumption rationale when state drops to `NONE` mid-gesture.

### FILE: `sources/desktop/kwin/src/plugins/mousemark/mousemark.kcfg`
- **Purpose:** Declarative configuration schema for effect settings.
- **Important symbols/config:**
  - Group: `Effect-mousemark`.
  - `LineWidth` default `3`.
  - `Color` default red (`255,0,0`).
  - Modifier booleans for free-draw and arrow-draw.
  - Defaults:
    - Free draw: `Meta + Shift`.
    - Arrow draw: `Meta + Ctrl + Shift`.
- **Dependencies:** KDE KConfigXT schema tooling.
- **Integration role:** Source of generated `MouseMarkConfig` API used by runtime and KCM.
- **Risks:** Boolean-per-modifier design allows zero-modifier combinations (runtime guards against drawing on `NoModifier`).
- **Study notes:** Central truth for persisted settings and defaults.

### FILE: `sources/desktop/kwin/src/plugins/mousemark/mousemark_config.cpp`
- **Purpose:** KCM implementation for editing visual settings and shortcuts, and pushing live reconfigure.
- **Important symbols/config:**
  - `K_PLUGIN_CLASS(KWin::MouseMarkEffectConfig)`.
  - `MouseMarkConfig::instance(KWIN_CONFIG)` + `addConfig(...)` binds UI to KConfigXT.
  - Creates KWin component action collection and two global actions matching effect clear actions.
  - `save()` writes shortcut settings and calls D-Bus:
    - `OrgKdeKwinEffectsInterface::reconfigureEffect("mousemark")`.
  - `updateSpinBoxSuffix()` uses pluralized “pixel(s)” suffix via `i18ncp`.
- **Dependencies:** KCModule, KActionCollection, KGlobalAccel, KShortcutsEditor UI, generated config, KWin effects D-Bus interface.
- **Integration role:** User-facing configuration endpoint that syncs both KConfig values and global shortcuts, then asks running KWin to reload effect config.
- **Risks:**
  - `qDebug()` in `save()` can add noisy logs.
  - Shortcut naming/text differs slightly from runtime labels (“Clear All Mouse Marks” vs “Clear Mouse Marks”).
- **Study notes:** Demonstrates dual persistence path: KConfigXT + KGlobalAccel shortcut storage.

### FILE: `sources/desktop/kwin/src/plugins/mousemark/mousemark_config.h`
- **Purpose:** Declaration of KCM class.
- **Important symbols/config:** `MouseMarkEffectConfig : KCModule`, overrides `load()`/`save()`, keeps `Ui::MouseMarkEffectConfigForm` and `KActionCollection*`.
- **Dependencies:** `kcmodule.h`, generated UI header.
- **Integration role:** Structural bridge between plugin factory and implementation in `mousemark_config.cpp`.
- **Risks:** Minimal; primarily boilerplate.
- **Study notes:** Clean, narrow interface.

### FILE: `sources/desktop/kwin/src/plugins/mousemark/mousemark_config.ui`
- **Purpose:** Qt Designer UI for effect settings.
- **Important symbols/config:**
  - Appearance group: `kcfg_LineWidth` (`1..10`), `kcfg_Color` (`KColorCombo`).
  - `KShortcutsEditor` configured for `GlobalAction`.
  - Modifier groups with checkboxes mapped to `kcfg_*` keys for free-draw and arrow-draw.
- **Dependencies:** Qt Widgets, `KColorCombo`, `KShortcutsEditor`.
- **Integration role:** Bound to KConfigXT by `addConfig`; shortcut editor bound via action collection.
- **Risks:** Layout text is static; no dynamic validation of conflicting modifier sets.
- **Study notes:** Object names are intentionally aligned with `.kcfg` entry names for auto-binding.

### FILE: `sources/desktop/kwin/src/plugins/mousemark/mousemarkconfig.kcfgc`
- **Purpose:** KConfigXT code-generation control file.
- **Important symbols/config:**
  - `File=mousemark.kcfg`
  - `ClassName=MouseMarkConfig`
  - `NameSpace=KWin`
  - `Singleton=true`
  - `Mutators=true`
- **Dependencies:** KDE kconfig compiler tooling.
- **Integration role:** Generates `MouseMarkConfig` class used by both runtime effect and KCM.
- **Risks:** Singleton/global config access simplifies usage but increases shared-state coupling.
- **Study notes:** Key reason both runtime and config UI reference the same generated API surface.

