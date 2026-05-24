# Research: sources/desktop/plasma-workspace/kcms/cursortheme/plasma-apply-cursortheme.cpp

Source group: `group-012553-ff1fca097159`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/CMakeLists.txt`
- **Purpose:** Build and install the Cursor Theme KCM (`kcm_cursortheme`) plus CLI helper (`plasma-apply-cursortheme`), wire generated config classes, and install metadata/config assets.
- **Important symbols/configuration:**
  - `kcmutils_add_qml_kcm(kcm_cursortheme ...)` defines a QML-based KCM plugin target.
  - `kcmutils_generate_module_data(...)` generates `CursorThemeData` from `cursorthemesettings` + `launchfeedbacksettings`.
  - `kconfig_add_kcfg_files(...)` generates settings classes with MOC integration.
  - `HAVE_X11` conditional links X11/Xfixes/Xcursor and Qt private GUI bits.
- **Dependencies:** Qt (`DBus`, `Quick`, `GuiPrivate`), KDE Frameworks (`KCMUtils`, `KIO`, `I18n`, `GuiAddons`, `WindowSystem`, `NewStuffCore`), local `krdb`.
- **Integration role:** Central build contract for both UI module and session apply utility; ties together shared xcursor logic and settings schema generation.
- **Risks:**
  - Uses `Qt::GuiPrivate` and X11 conditionals, which can be fragile across Qt/platform changes.
  - Mixed shared sources across plugin and CLI can drift if future edits assume one runtime.
- **Study notes:** Map generated files (`cursorthemedata.h`, `*settings.h`) to runtime property exposure in `kcmcursortheme.*`.

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/Messages.sh`
- **Purpose:** i18n extraction script for this KCM.
- **Important symbols/configuration:**
  - `$EXTRACTRC` over `*.kcfg` into `rc.cpp`.
  - `$XGETTEXT` over `*.cpp` and `*.qml` into `kcm_cursortheme.pot`.
- **Dependencies:** KDE translation tooling environment (`EXTRACTRC`, `XGETTEXT`, `$podir`).
- **Integration role:** Ensures UI/config strings participate in KDE localization pipeline.
- **Risks:** Shell `find` expression precedence is easy to misread; behavior depends on KDE tooling wrappers.
- **Study notes:** Verify extraction coverage when adding new file types or directories.

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/cursorthemesettings.kcfg`
- **Purpose:** Declarative schema for cursor theme settings stored in `kcminputrc`.
- **Important symbols/configuration:**
  - Group `Mouse`.
  - `cursorTheme` (String, default `default`).
  - `cursorSize` (Int, default `24`).
- **Dependencies:** KConfigXT codegen and consumers of `CursorThemeSettings`.
- **Integration role:** Persistent state backing KCM selection and CLI apply behavior.
- **Risks:** Default values may not match actual installed theme capabilities on all systems.
- **Study notes:** Cross-check how unavailable sizes are resolved at runtime (`updateSizeComboBox`, CLI size fallback).

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/cursorthemesettings.kcfgc`
- **Purpose:** KConfigXT generation directives for `cursorthemesettings.kcfg`.
- **Important symbols/configuration:**
  - `ClassName=CursorThemeSettings`.
  - `Mutators`, `DefaultValueGetters`, `GenerateProperties`, `Notifiers`, `ParentInConstructor` enabled.
- **Dependencies:** `kconfig_add_kcfg_files(...)` in CMake.
- **Integration role:** Produces QObject-friendly settings API used by QML/KCM/CLI.
- **Risks:** Property/notifier contracts can break QML bindings if field names change.
- **Study notes:** Generated properties are relied on directly via Q_PROPERTY exposure in `CursorThemeConfig`.

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/kcm_cursortheme.json`
- **Purpose:** Plugin metadata for System Settings discovery, labeling, categorization, search keywords, and docs path.
- **Important symbols/configuration:**
  - `KPlugin` block: name/description/icon/bug URL with many localized variants.
  - `X-KDE-Keywords` (and localized keyword lists) for discoverability.
  - `X-KDE-System-Settings-Parent-Category: "themes"`, `X-KDE-Weight: 80`.
- **Dependencies:** KDE plugin metadata loader and System Settings UI.
- **Integration role:** User-facing identity and search indexing for the KCM.
- **Risks:** Large manual keyword/translation payload can become inconsistent or stale.
- **Study notes:** Runtime behavior is mostly declarative; functional logic resides in `kcmcursortheme.*` and xcursor classes.

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/kcmcursortheme.cpp`
- **Purpose:** Main KCM controller implementation: model wiring, settings sync, install/remove theme flow, and apply/save behavior.
- **Important symbols/configuration:**
  - `K_PLUGIN_FACTORY_WITH_JSON(...)` registers `CursorThemeConfig` + `CursorThemeData`.
  - Registers QML types: `PreviewWidget`, `SortProxyModel`, `CursorThemeSettings`, `LaunchFeedbackSettings`.
  - `updateSizeComboBox()` computes available sizes, nearest fallback, and enables/disables resize UI.
  - `save()` calls `applyTheme(...)`, removes pending-deletion themes, emits global cursor-change notification.
  - `installThemeFromFile()` handles local/remote archives via `KIO::file_copy` + temporary file.
  - `installThemeFile()` validates tar layout (`index.theme` + `cursors`) and installs into `~/.icons`.
  - `removeThemes()` deletes marked themes asynchronously via `KIO::del`.
- **Dependencies:** Qt models/signals, KIO jobs, KTar archive handling, KMessageBox, X11 headers/extensions, shared `themeapplicator`/`thememodel`.
- **Integration role:** Core business logic bridging UI, persistence, filesystem operations, and session-level cursor application.
- **Risks:**
  - Async delete/install flows can race with model refreshes (noted in TODO comments).
  - Replacement of currently used theme may cause cursor inconsistencies until restart.
  - Validity assumptions around default index and model rows include unlikely assert path.
- **Study notes:** High-value area for behavior audits: size fallback policy, pending deletion semantics, and kiosk immutability handling.

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/kcmcursortheme.h`
- **Purpose:** Public class contract for `CursorThemeConfig` KCM module.
- **Important symbols/configuration:**
  - QML-facing `Q_PROPERTY` set for settings objects, capability flags, models, download state, preferred size.
  - `Q_INVOKABLE` mapping helpers (`cursorSizeIndex`, `cursorThemeFromIndex`, etc.) for UI binding.
  - Slots for GHNS entry changes and install-from-URL.
  - Private state tracks models, generated settings data, temp install file, active copy job.
- **Dependencies:** `KQuickManagedConfigModule`, generated settings headers, KNS entry type, KIO job pointer.
- **Integration role:** Defines the API boundary consumed by QML and plugin factory registration.
- **Risks:** API changes here directly impact QML bindings and generated UI behavior.
- **Study notes:** `preferredSize` comment documents cross-theme size continuity logic; useful for UX reasoning/tests.

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/launchfeedbacksettings.kcfg`
- **Purpose:** Declarative schema for launch/busy feedback behavior in `klaunchrc`.
- **Important symbols/configuration:**
  - `BusyCursorSettings`: `blinking`, `bouncing`, `cursorTimeout`.
  - `FeedbackStyle`: `busyCursor`, `taskbarButton`.
  - `TaskbarButtonSettings`: `taskbarTimeout`.
- **Dependencies:** KConfigXT generation and any KCM/QML UI exposing launch feedback.
- **Integration role:** Co-located with cursor theme KCM to manage cursor-related startup feedback toggles.
- **Risks:** Shared key names like `Timeout` in multiple groups require group-sensitive access to avoid confusion.
- **Study notes:** Verify where each generated property is surfaced in QML and whether all are actively used.

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/launchfeedbacksettings.kcfgc`
- **Purpose:** Codegen directives for `LaunchFeedbackSettings`.
- **Important symbols/configuration:** Same generation flags as cursor settings (`Mutators`, properties, notifiers, parent ctor).
- **Dependencies:** CMake `kconfig_add_kcfg_files`.
- **Integration role:** Generates QObject/property API for launch feedback controls.
- **Risks:** Renaming entries/groups can silently break property lookups in QML/C++.
- **Study notes:** Keep generation flags aligned with `CursorThemeSettings` for predictable binding behavior.

## FILE: `sources/desktop/plasma-workspace/kcms/cursortheme/plasma-apply-cursortheme.cpp`
- **Purpose:** CLI utility to apply cursor theme for current Plasma session, optionally list themes and set specific size.
- **Important symbols/configuration:**
  - `applyThemeAndSize(...)`: validates `--size`, warns and falls back to default if unavailable.
  - CLI options: positional `cursortheme`, `--list-themes`, `--size`.
  - Normalizes path-like/`*` suffixed theme inputs (KNewStuff-installed pattern).
  - Saves `CursorThemeSettings`, applies theme, and emits `notifyKcmChange(GlobalChangeType::CursorChanged)`.
- **Dependencies:** Qt app/CLI classes, generated settings, `CursorThemeModel`, shared `applyTheme`, KDE i18n.
- **Integration role:** Non-GUI integration point for scripting/automation and GHNS-adjacent workflows.
- **Risks:**
  - Returns warning-style failures as `-1`, which may be coarse for automation.
  - Requires GUI-capable application object despite CLI usage.
- **Study notes:** Good reference for minimal “apply” flow independent of KCM UI; useful for testing theme resolution behavior.

