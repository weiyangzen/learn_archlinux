# Research: sources/desktop/plasma-desktop/po/el/kcm_device_automounter.po

Source group: `group-012014-199e64108a07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/el/kaccess.po`
- **Purpose:** Greek localization for the `kaccess` accessibility helper (AccessX gestures, modifier/locking key state feedback, screen reader toggle).
- **Important symbols/config:** Strings tied to `kaccess.cpp` and `main.cpp`; heavy use of `%1..%4` placeholders in confirmation dialogs; many legacy obsolete entries (`#~`) preserved for history.
- **Dependencies:** KDE i18n/gettext pipeline, runtime `kaccess` component, AccessX feature names (`Slow keys`, `Bounce keys`, etc.).
- **Integration role:** Supplies end-user prompts/notifications for enabling/disabling keyboard accessibility features triggered by gestures or apps.
- **Risks:** POT date is 2026-05-09 while PO revision is 2024-08-11; likely untranslated/new strings in upstream. Placeholder accuracy is critical in multi-option dialogs.
- **Study notes:** Review consistency between “gesture” vs “shortcut” terminology and ensure identical feature labels across `kaccess` and `kcm_access`.

### `sources/desktop/plasma-desktop/po/el/kcm_access.po`
- **Purpose:** Greek localization for Accessibility KCM (QML-based settings for bell, keyboard filters, mouse keys, screen reader, zoom/magnifier, invert, shake pointer, colorblindness correction).
- **Important symbols/config:** Large set of `kcfg` labels (`kcmaccessibility*.kcfg`) and UI strings in `ui/*.qml`; many entries are empty (`msgstr ""`) or fuzzy.
- **Dependencies:** KCM backend (`kcmaccess.cpp`), KWin effects, Orca integration via `gsettings`, QML controls, KDE notification KCM.
- **Integration role:** Central translation layer for modern Plasma accessibility settings pages and effect toggles.
- **Risks:** Significant untranslated UI terms (especially new effect categories/options) can produce mixed-language UX. Fuzzy strings may lag semantic updates.
- **Study notes:** Prioritize untranslated items in `ui/ZoomMagnifier.qml`, `ColorblindnessCorrection.qml`, and KWin shortcut labels for user-facing completeness.

### `sources/desktop/plasma-desktop/po/el/kcm_activities.po`
- **Purpose:** Greek translation for Activities KCM (activity creation/editing/deletion, privacy/power behavior toggles, switch shortcuts).
- **Important symbols/config:** Strings from `activityconfig.cpp` and `ui/ActivityEditor.qml`/`ui/main.qml`; includes new wording around tracking and auto screen/power behavior.
- **Dependencies:** Activity Manager backend, QML UI, activity lifecycle actions.
- **Integration role:** Localizes core workflow for managing Plasma Activities.
- **Risks:** Some obsolete/fuzzy historical strings indicate recent UX text churn; ensure current privacy wording is aligned with behavior semantics.
- **Study notes:** Verify consistency of “tracking” phrasing with `kcm_recentFiles` privacy/history language.

### `sources/desktop/plasma-desktop/po/el/kcm_baloofile.po`
- **Purpose:** Greek localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** UI strings in `ui/main.qml` for pause/resume indexer, delete index data, index scope (nothing/names/names+contents), hidden files, include/exclude locations.
- **Dependencies:** Baloo indexer service, KRunner/launcher metadata consumers, QML settings UI.
- **Integration role:** Translates user controls that directly affect system-wide search/index behavior.
- **Risks:** Several fuzzy entries around destructive actions (`Delete Index Data`) and status wording; mistranslation could confuse high-impact operations.
- **Study notes:** Check action labels that toggle state (`Pause`/`Resume`) and ensure warning text clearly communicates reindex cost.

### `sources/desktop/plasma-desktop/po/el/kcm_desktoppaths.po`
- **Purpose:** Greek translation for standard user folders paths KCM (Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects).
- **Important symbols/config:** Modern `ui/main.qml` labels and tooltips plus `UrlRequester.qml` action; many strings replaced older “path” naming.
- **Dependencies:** XDG user-dirs/path management backend, QML path request controls.
- **Integration role:** Localizes folder-location configuration used by file dialogs and desktop integration.
- **Risks:** Fuzzy-marked labels show ongoing terminology changes; inaccurate wording can mislead about open/save defaults vs storage location.
- **Study notes:** Align folder-name capitalization and phrasing with other KDE modules for cross-KCM consistency.

### `sources/desktop/plasma-desktop/po/el/kcm_device_automounter.po`
- **Purpose:** Greek localization for removable device automount KCM.
- **Important symbols/config:** UI text from `DeviceAutomounterKCM.ui` and runtime model labels/tooltips from `DeviceModel.cpp` (`On Login`, `On Attach`, device groups, UDI info).
- **Dependencies:** Solid/hardware device detection, automount policy backend, KCM UI widgets.
- **Integration role:** Provides policy explanation and per-device override messaging for automount behavior.
- **Risks:** Dense explanatory paragraphs are translation-sensitive; any ambiguity around “remembered devices” can cause privacy/security misunderstandings.
- **Study notes:** Re-check long `whatsThis` strings for clarity and minor duplication artifacts (“επόμενη φορά. επόμενη φορά.” appears in current text).

### `sources/desktop/plasma-desktop/po/el/kcm_gamecontroller.po`
- **Purpose:** Greek localization for Game Controller KCM (device info, live buttons/axes state, controller-as-input toggle).
- **Important symbols/config:** Device type/controller type/button name enums from `device.cpp`, models (`axesmodel`, `buttonmodel`, `hatmodel`), and `ui/main.qml` status/help text.
- **Dependencies:** Gamepad input stack, device classification backend, QML diagnostics UI.
- **Integration role:** Translates hardware diagnostics and behavioral option to map controllers to pointer/keyboard in Plasma.
- **Risks:** Many untranslated strings (`msgstr ""`) for device types/buttons/connection types create partial English UI.
- **Study notes:** Prioritize enum-like labels first (device/controller/button names), since they appear repeatedly and impact usability most.

### `sources/desktop/plasma-desktop/po/el/kcm_kded.po`
- **Purpose:** Greek localization for Background Services (kded6) KCM.
- **Important symbols/config:** Error messages from `kcmkded.cpp`; UI status and controls in `ui/main.qml` for startup toggles and run-state actions.
- **Dependencies:** `kded6` daemon, service manager DBus integration, QML KCM.
- **Integration role:** Localizes service start/stop and autoload management for KDE background components.
- **Risks:** Critical error text must stay precise (`start` vs `stop` failures, saved-change notification failures). One source string has likely typo (“saved changed”), mirrored into translation context.
- **Study notes:** Validate accessibility text for toggle buttons since actions invert based on current state.

### `sources/desktop/plasma-desktop/po/el/kcm_keyboard.po`
- **Purpose:** Greek localization for Keyboard KCM (layouts, model, repeat behavior, switching policy, bindings, preview tool).
- **Important symbols/config:** Backend strings (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett`); extensive QML UI across desktop/phone/switching/keybindings dialogs.
- **Dependencies:** XKB data/model parsing, KGlobalAccel actions, layout preview app (`tastenbrett`), QML KCM pages.
- **Integration role:** Translates core keyboard behavior and layout switching UX used across session.
- **Risks:** Some new entries remain untranslated (e.g., reset/accessibility labels), and several labels seem semantically drifted in Greek (“Change layout” mapped to “spare layouts” in places).
- **Study notes:** Audit shortcut-related labels for semantic correctness; this file is large and high-impact, so terminological consistency is essential.

### `sources/desktop/plasma-desktop/po/el/kcm_keys.po`
- **Purpose:** Greek localization for Global Shortcuts KCM (applications/commands/system/common actions, import/export schemes, conflict resolution).
- **Important symbols/config:** Conflict dialogs in `kcm_keys.cpp`, backend errors (`globalaccelmodel.cpp`), category labels (`standardshortcutsmodel.cpp`), major UI flows in `ui/main.qml` and `ui/ShortcutActionDelegate.qml`.
- **Dependencies:** Global shortcuts daemon/service, shortcut scheme files (`*.kksrc`), custom command integration.
- **Integration role:** User-facing translation for assigning/reassigning shortcuts and managing schemes.
- **Risks:** Several translator identity fields empty; many fuzzy/new strings around accessibility labels and undo-delete flows. Conflict-resolution text must preserve placeholders and action context.
- **Study notes:** Verify consistency between “delete shortcut,” “remove all shortcuts,” and deferred deletion/undo messaging to avoid destructive-action confusion.

### `sources/desktop/plasma-desktop/po/el/kcm_krunnersettings.po`
- **Purpose:** Greek localization for KRunner behavior settings (position, history mode, clear history scope, plugin configuration entry point).
- **Important symbols/config:** `ui/main.qml` radio groups for screen position/history behavior and activity-specific history clearing actions.
- **Dependencies:** KRunner history subsystem, Activities integration, plugin management KCM linkage.
- **Integration role:** Localizes quick settings that affect launcher/search interaction model.
- **Risks:** Mostly fuzzy-tagged modernized context strings; wrong translation here can blur difference between “suggestions” and “auto-complete”.
- **Study notes:** Keep wording aligned with `kcm_plasmasearch` and `kcm_recentFiles` where search/history semantics overlap.

### `sources/desktop/plasma-desktop/po/el/kcm_landingpage.po`
- **Purpose:** Greek translation for System Settings landing page quick controls (theme mode, animation speed, click behavior, shortcuts to common pages).
- **Important symbols/config:** KConfig keys in `landingpage_kdeglobalssettings.kcfg` (color scheme, single-click, auto look-and-feel, animation factor) and UI labels in `ui/main.qml`/`LookAndFeelBox.qml`.
- **Dependencies:** Global look-and-feel packages, KDE globals settings, day/night automatic theme logic.
- **Integration role:** First-touch settings surface; translation clarity strongly affects discoverability.
- **Risks:** Several untranslated strings (`Automatic`, theme actions, global theme labels) lead to mixed language in a high-visibility page.
- **Study notes:** Prioritize this file for localization completeness due to its onboarding/landing-page prominence.

### `sources/desktop/plasma-desktop/po/el/kcm_plasmasearch.po`
- **Purpose:** Greek localization for Plasma Search plugin management and KRunner plugin installer dialogs.
- **Important symbols/config:** Plugin section names (`Favorite/Available Plugins`), UI actions (`Configure KRunner`, `Get New Plugins`), installer warnings/confirmations in `plugininstaller/*`.
- **Dependencies:** KRunner plugin ecosystem, PackageKit/Zypper/script-based install paths, file operations for installer backend.
- **Integration role:** Translates both safe plugin toggling UI and security-sensitive installation prompts.
- **Risks:** Security warning text accuracy is critical (“Accept Risk And Continue”, script trust warnings). Any softening/ambiguity could reduce user caution.
- **Study notes:** Review all risk/confirmation dialogs for strong, unambiguous Greek phrasing and consistent imperative tone.

### `sources/desktop/plasma-desktop/po/el/kcm_recentFiles.po`
- **Purpose:** Greek localization for recent files/activity history retention and clearing policies.
- **Important symbols/config:** KConfig entries in `kactivitymanagerd_plugins_settings.kcfg`; retention/forget options and UI labels from `kcm_recentFiles.cpp` and `ui/RecentFiles.ui`.
- **Dependencies:** Activity Manager scoring/history plugin, application allow/block lists.
- **Integration role:** Localizes privacy/history controls that govern document usage tracking.
- **Risks:** Translation of retention/forget semantics must be exact; ambiguity could cause unintended history retention or deletion expectations.
- **Study notes:** Cross-check terminology with Activities and KRunner history modules to keep privacy language coherent across settings.

