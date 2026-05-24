# Research: sources/desktop/plasma-workspace/kcms/autostart/kcm_autostart.json

Source group: `group-012544-598d4313e5b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/kcms/autostart/CMakeLists.txt`
- **Purpose:** Build and register the `kcm_autostart` QML KCM plugin and wire optional systemd/journald support.
- **Important symbols/config:** `TRANSLATION_DOMAIN="kcm_autostart"`, `HAVE_SYSTEMD` compile define, `kcmutils_add_qml_kcm(...)`, logging category `org.kde.plasma.kcm_autostart`.
- **Dependencies:** Qt6 (`Quick`, `DBus`), KF6 (`I18n`, `KIOCore`, `KIOWidgets`, `KCMUtilsQuick`), `PW::KWorkspace`, optional `libsystemd` via `pkg_check_modules(JOURNALD ...)`.
- **Integration role:** Central build contract for this KCM; toggles code paths in `unit.cpp` / `autostartmodel.h` via `HAVE_SYSTEMD`.
- **Risks:** If `SYSTEMD_FOUND` is true but `libsystemd` dev package is missing, configure fails (`REQUIRED`); behavior differs significantly across builds due to conditional macro.
- **Study notes:** Confirm how `SYSTEMD_FOUND` is set at top-level Plasma workspace CMake and whether non-systemd builds are covered by CI.

### FILE: `sources/desktop/plasma-workspace/kcms/autostart/Messages.sh`
- **Purpose:** Extract translatable strings from `*.cpp` and `*.qml` into `kcm_autostart.pot`.
- **Important symbols/config:** Uses `$XGETTEXT`, outputs to `$podir/kcm_autostart.pot`.
- **Dependencies:** Translation tooling environment variables and shell `find`.
- **Integration role:** i18n pipeline entry point for this module.
- **Risks:** Backtick command substitution and unquoted `find` output can be fragile with unusual filenames; likely acceptable in repo-controlled tree.
- **Study notes:** Verify this script is invoked by KDE l10n automation and includes all runtime UI text (especially QML files not shown here).

### FILE: `sources/desktop/plasma-workspace/kcms/autostart/autostart.cpp`
- **Purpose:** KCM plugin entry class (`Autostart`) that exposes `AutostartModel` to QML and triggers model loading.
- **Important symbols/config:** `K_PLUGIN_CLASS_WITH_JSON(Autostart, "kcm_autostart.json")`; registers uncreatable QML types `AutostartModel` and `Unit`; `setButtons(Help)`.
- **Dependencies:** `KQuickConfigModule`, plugin metadata JSON, model/unit classes.
- **Integration role:** Thin controller between System Settings plugin framework and model-backed QML UI.
- **Risks:** `save()` and `defaults()` are no-ops, so KCM’s standard apply/default lifecycle is intentionally bypassed; all edits appear immediate/side-effect-driven.
- **Study notes:** Check QML for whether it relies exclusively on immediate actions (`Q_INVOKABLE` methods) rather than KCM apply semantics.

### FILE: `sources/desktop/plasma-workspace/kcms/autostart/autostart.h`
- **Purpose:** Public interface for KCM class, including exposed `model` property.
- **Important symbols/config:** `Q_PROPERTY(AutostartModel *model READ model CONSTANT)`; overrides `load/save/defaults`.
- **Dependencies:** `KQuickConfigModule`, `AutostartModel`.
- **Integration role:** Defines what QML can bind to from the KCM root object.
- **Risks:** `CONSTANT` model pointer means model object lifecycle is fixed; any reset must happen internally (which it does via `load()`).
- **Study notes:** No extra state here; most behavior and risks live in `AutostartModel`.

### FILE: `sources/desktop/plasma-workspace/kcms/autostart/autostartmodel.cpp`
- **Purpose:** Core autostart data/model layer: discovers entries, exposes list roles, adds/edits/removes scripts/apps, bridges to systemd `Unit`.
- **Important symbols/config:** `AutostartEntry` loading/filtering, `usingSystemdBoot()`, `systemdEscape()`, source buckets (`XdgAutoStart`, `XdgScripts`, `PlasmaShutdown`, `PlasmaEnvScripts`), role mapping, async KIO jobs, sorted ordering via `QCollator`.
- **Dependencies:** KDE config/desktop/KIO/service/dialog APIs, Qt model/view + DBus + filesystem, `AutostartScriptDesktopFile`, `Unit`.
- **Integration role:** Main backend for QML KCM. Handles both freedesktop `.desktop` autostart and Plasma-specific script dirs, plus unit-status enrichment for systemd-backed entries.
- **Risks:**  
  - Entry enablement filter drops hidden/non-KDE entries and invalid `TryExec`; can hide user-expected items.  
  - `removeEntry(int row)` does not validate bounds before `m_entries.at(row)` (possible crash if UI sends bad index).  
  - `reloadEntry` replaces entry and emits `dataChanged` but does not recreate/rebind `Unit`; edited entry may lose/retain stale unit association depending on path/source changes.  
  - `systemdEscape` appears custom/minimal; mismatches with true systemd escaping could break unit lookup for unusual names.  
  - Async KIO operations mutate model later; race potential if list ordering changes between request and callback.
- **Study notes:** Inspect corresponding QML for index safety and signal handling. Review `autostartscriptdesktopfile.h/.cpp` for desktop-file generation correctness and escaping. Validate how `Unit` is refreshed after edits and resorts.

### FILE: `sources/desktop/plasma-workspace/kcms/autostart/autostartmodel.h`
- **Purpose:** Declares list model API, roles, source enum, signals, and private helpers for autostart management.
- **Important symbols/config:** `Q_PROPERTY(bool usingSystemdBoot ...)`, role enum, source enum with `Q_ENUM`, `Q_INVOKABLE` mutators, compile-time `haveSystemd` from `HAVE_SYSTEMD`.
- **Dependencies:** Qt model/DBus/file APIs, `KService`, `Unit`, optional systemd macro from CMake.
- **Integration role:** Contract consumed by QML and by `Autostart` KCM wrapper.
- **Risks:** Public invokables accept row/path inputs from UI; header suggests no explicit guard on all mutators (confirmed partly in cpp). `AutostartEntry` stores raw `Unit*`, so ownership expectations rely on QObject parenting and careful deletion paths.
- **Study notes:** Track pointer lifecycle: units created with `this` parent and sometimes manually deleted; verify no double-delete/leak across replace/remove/reset scenarios.

### FILE: `sources/desktop/plasma-workspace/kcms/autostart/kcm_autostart.json`
- **Purpose:** KDE plugin metadata for discovery, naming, categorization, docs path, icon, keywords, and translations.
- **Important symbols/config:** `KPlugin` block, `X-DocPath`, `X-KDE-System-Settings-Parent-Category`, `X-KDE-Weight`, extensive localized `Name`/`Description`/keywords.
- **Dependencies:** KDE plugin loader and System Settings metadata conventions.
- **Integration role:** Makes module visible in settings UI/search and links bug reporting/docs.
- **Risks:** Metadata drift risk (keywords/docs path become stale); otherwise low runtime risk.
- **Study notes:** If search discoverability issues occur, this JSON and keyword localization are first places to inspect.

### FILE: `sources/desktop/plasma-workspace/kcms/autostart/unit.cpp`
- **Purpose:** Represents a systemd user unit backing an autostart item; fetches state/description/time/logs over DBus and journald, and supports start/stop actions.
- **Important symbols/config:** `STATE_MAP` (active-state localization), `setId()->loadAllProperties()`, DBus `GetUnit` + `GetAll`, `PropertiesChanged` subscription, `getLastJournalEntries()` with `HAVE_SYSTEMD` guard.
- **Dependencies:** Qt DBus async APIs, KDE i18n/config, optional `libsystemd` journal API.
- **Integration role:** Per-entry operational/status layer used by model/UI to show runtime state and logs and trigger unit control.
- **Risks:**  
  - In `getLastJournalEntries`, on `sd_journal_open` failure it calls `sd_journal_close(journal)` even though `journal` may be uninitialized.  
  - HTML log formatting is built in C++ with `<font>` tags and later interpreted in QML; potential rendering/sanitization concerns if message text includes markup-like content.  
  - No explicit unsubscribe from DBus signals; lifetime relies on QObject destruction and connection scoping.  
  - `start()`/`stop()` send fire-and-forget messages without reply/error handling.
- **Study notes:** Validate journal error path safety and consider guarding `sd_journal_close` only when open succeeded. Check QML log viewer for rich-text handling and escaping.

### FILE: `sources/desktop/plasma-workspace/kcms/autostart/unit.h`
- **Purpose:** Declares `Unit` QObject API/properties/signals/slots for systemd state and logs.
- **Important symbols/config:** QML-visible properties (`activeState`, `activeStateValue`, `description`, `timeActivated`, `logs`, `invalid`), invokables (`start`, `stop`, `reloadLogs`), DBus constants for systemd manager/unit interfaces.
- **Dependencies:** Qt QObject + DBus types.
- **Integration role:** Type exposed to QML (registered by `Autostart` class), attached per entry in model for runtime controls.
- **Risks:** `invalid` default/updates are stateful and partly error-driven; if initial DBus calls fail, UI must handle partially populated object robustly.
- **Study notes:** Cross-check QML bindings for null `Unit*` entries (Plasma env/shutdown scripts intentionally have none).

