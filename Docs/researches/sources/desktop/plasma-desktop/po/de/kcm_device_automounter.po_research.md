# Research: sources/desktop/plasma-desktop/po/de/kcm_device_automounter.po

Source group: `group-011992-7f965dddb912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/de/kaccess.po`
- **Purpose:** German localization for the `kaccess` accessibility helper (AccessX state changes, gesture-triggered confirmations, screen reader toggle).
- **Important symbols/config:** Strings map to `kaccess.cpp`/`main.cpp` for modifier-lock state messages, feature names (`Slow/Bounce/Sticky/Mouse keys`), and confirmation dialog options.
- **Dependencies:** KDE i18n (`kde-format`), AccessX keyboard features, notification/shortcut categories, `kaccess` runtime.
- **Integration role:** Provides user-facing text for live accessibility state notifications and safety prompts when keyboard gestures/apps request changes.
- **Risks:** Incorrect `%1..%4` placeholder handling would break multi-feature confirmation prompts; stale `#~` entries show legacy UI drift.
- **Study notes:** Good file to trace AccessX UX flow end-to-end from gesture detection to confirmation messaging.

## `sources/desktop/plasma-desktop/po/de/kcm_access.po`
- **Purpose:** German localization for the Accessibility KCM (System Settings module) spanning many QML pages and KConfig schemas.
- **Important symbols/config:** `kcmaccessibility*.kcfg` keys (sticky/slow/bounce/mouse keys, bell, screen reader, zoom, invert, shake pointer, colorblindness correction); rich UI text in `ui/*.qml`.
- **Dependencies:** KWin effects (invert/zoom/shake/colorblindness), Orca (`gsettings`, `orca --setup`), notifications KCM, Wayland-only zoom scroll gestures.
- **Integration role:** Defines almost all accessibility settings labels/tooltips for Plasma’s modern QML KCM.
- **Risks:** Very large surface area; terminology consistency risk across related modules (`kaccess` vs `kcm_access`), plus platform-conditional wording (X11/Wayland).
- **Study notes:** Central localization artifact for accessibility; useful anchor for mapping feature flags to visible UI.

## `sources/desktop/plasma-desktop/po/de/kcm_activities.po`
- **Purpose:** German strings for Activities management KCM (create/edit/delete activities and behavior toggles per activity).
- **Important symbols/config:** `ActivityEditor.qml` fields (icon/name/description/shortcut), privacy/power behavior toggles, delete confirmation dialog text.
- **Dependencies:** Activity Manager backend (`activityconfig.cpp`), QML activity list/editor.
- **Integration role:** Localizes administrative workflow for activity lifecycle.
- **Risks:** Activity name interpolation (`%1`) in destructive actions; needs precise quoting for deletion confirmations.
- **Study notes:** Includes historical `#~` privacy/history controls now removed from active UI, indicating scope reduction/refactor.

## `sources/desktop/plasma-desktop/po/de/kcm_baloofile.po`
- **Purpose:** German localization for File Search/Baloo indexing KCM.
- **Important symbols/config:** Indexer state actions (pause/resume), indexing scope radios, hidden files toggle, include/exclude locations, progress/status strings.
- **Dependencies:** Baloo indexer service, KRunner/launcher metadata consumers, QML file picker dialogs.
- **Integration role:** User control plane for enabling/disabling and scoping desktop indexing.
- **Risks:** High-impact warnings (delete index data) must remain unambiguous; `%1` size placeholder critical for trust.
- **Study notes:** Active strings reflect modern simplified indexing UX versus extensive legacy `#~` advanced filtering content.

## `sources/desktop/plasma-desktop/po/de/kcm_desktoppaths.po`
- **Purpose:** German localization for standard user folders/path mapping KCM.
- **Important symbols/config:** Labels/tooltips for desktop/documents/downloads/videos/pictures/music/public/templates/projects folders; shared URL requester text.
- **Dependencies:** QML UI (`ui/main.qml`, `ui/UrlRequester.qml`), XDG user dirs semantics.
- **Integration role:** Localizes defaults and explanations used when remapping core user directories.
- **Risks:** Misleading folder descriptions can cause user data-placement mistakes.
- **Study notes:** Modern file focuses on path labels; large `#~` block shows unrelated historical desktop behavior settings removed from this KCM.

## `sources/desktop/plasma-desktop/po/de/kcm_device_automounter.po`
- **Purpose:** German localization for removable-media automount policy KCM.
- **Important symbols/config:** Per-device automount columns (`On Login`, `On Attach`), “unknown devices” policy, “Forget Device” behavior text.
- **Dependencies:** `DeviceModel.cpp`, Solid hardware enumeration, UI form `DeviceAutomounterKCM.ui`.
- **Integration role:** Controls global and per-device mount automation with remembered-device model.
- **Risks:** Policy wording is subtle; mistranslation could invert privacy/security expectations (known vs unknown devices).
- **Study notes:** Useful for understanding remembered-device state machine and override precedence.

## `sources/desktop/plasma-desktop/po/de/kcm_gamecontroller.po`
- **Purpose:** German localization for game controller settings/test KCM.
- **Important symbols/config:** Device/controller type enums, button/axis labels/states, connection type (`USB`/`Bluetooth`), pointer+keyboard emulation toggle.
- **Dependencies:** SDL-like controller abstraction in `device.cpp`, QML live diagnostics (`ui/main.qml`).
- **Integration role:** Exposes controller identification and live input testing in Plasma settings.
- **Risks:** Input-label correctness is essential for diagnostics; mistranslated control names degrade usability.
- **Study notes:** Includes explicit sleep/lock warning when controller is active, showing integration with session inhibition concerns.

## `sources/desktop/plasma-desktop/po/de/kcm_kded.po`
- **Purpose:** German localization for background services manager KCM (`kded6` services).
- **Important symbols/config:** Start/stop failure messages, startup toggle labels, running/not-running filters, in-line service-manager status notices.
- **Dependencies:** `kcmkded.cpp`, `kded6` daemon communication, QML service list UI.
- **Integration role:** Localizes service lifecycle and autoload management UI.
- **Risks:** Error strings must preserve `%1` service identifiers; typo in source-like phrase (“saved changed”) may propagate confusion.
- **Study notes:** Contains guidance text encouraging bug reporting when disabling services as workaround.

## `sources/desktop/plasma-desktop/po/de/kcm_keyboard.po`
- **Purpose:** German localization for keyboard model/layout/switching/repeat KCM and keyboard preview tool.
- **Important symbols/config:** Layout switching actions (`bindings.cpp`), model vendor formatting, repeat delay/rate, spare layouts concept, switching policy, legacy X11 shortcuts.
- **Dependencies:** XKB data/model (`xkboptionsmodel.cpp`), QML pages (`main`, `Switching`, `KeyBindings`, `LayoutDialog`), preview app `tastenbrett`.
- **Integration role:** Core localization for keyboard behavior and multilingual layout workflows.
- **Risks:** Shortcut text and policy wording must be exact to avoid misconfiguration; X11/Wayland distinction is important.
- **Study notes:** Strong indicator of migration path from legacy shortcut model to newer global shortcut handling.

## `sources/desktop/plasma-desktop/po/de/kcm_keys.po`
- **Purpose:** German localization for global shortcuts KCM (applications, commands, system services, common actions).
- **Important symbols/config:** Conflict-resolution dialogs, import/export scheme flows (`*.kksrc`), custom command editing, default vs custom shortcut states.
- **Dependencies:** Global shortcuts daemon/service (`globalaccelmodel`, `kcm_keys.cpp`), QML shortcut editor delegates.
- **Integration role:** User-facing control for assigning and resolving global accelerator mappings.
- **Risks:** Conflict prompts with `%1..%5` placeholders are high-risk for wrong reassignment context; one visible typo (“anscheinen”).
- **Study notes:** Good source for studying shortcut ownership model and transaction-like apply/undo semantics.

## `sources/desktop/plasma-desktop/po/de/kcm_krunnersettings.po`
- **Purpose:** German localization for KRunner behavior settings (position, history mode, plugin entry point).
- **Important symbols/config:** Position radios (`Top`/`Center`), history behavior (`Disabled`/suggestions/autocomplete), per-activity history clearing actions.
- **Dependencies:** QML page integrates with Activities and plugin management entry.
- **Integration role:** Lightweight preferences layer for launcher/search-bar behavior.
- **Risks:** History/privacy options are nuanced; wording must clearly distinguish suggestions vs autocomplete.
- **Study notes:** Complements `kcm_plasmasearch` (plugin enablement) rather than duplicating it.

## `sources/desktop/plasma-desktop/po/de/kcm_landingpage.po`
- **Purpose:** German localization for System Settings landing/quick-settings page.
- **Important symbols/config:** `landingpage_kdeglobalssettings.kcfg` keys for color scheme, single-click behavior, auto day/night look-and-feel switching, animation speed.
- **Dependencies:** Global theme subsystem, KDE globals settings, quick links to other KCMs.
- **Integration role:** First-touch UX for common appearance/behavior toggles.
- **Risks:** Light/dark automatic tooltip (`%1/%2`) must remain clear; quick-setting phrasing affects discoverability.
- **Study notes:** Acts as routing UI to deeper modules; minimal but high-visibility copy.

## `sources/desktop/plasma-desktop/po/de/kcm_plasmasearch.po`
- **Purpose:** German localization for Plasma search plugin management (favorites + available plugins) and plugin installer flows.
- **Important symbols/config:** Favorites toggles, “Configure KRunner”, “Get New Plugins”, installer safety dialogs (scripts, PackageKit, RPM/zypper paths).
- **Dependencies:** KRunner plugins, Application Launcher, Overview effect, installer helper binaries/jobs.
- **Integration role:** Governs plugin enablement priority and third-party plugin installation UX.
- **Risks:** Security-warning copy is critical; mistranslation could weaken user consent around script execution.
- **Study notes:** Contains both settings UI text and operational installer error/status strings.

## `sources/desktop/plasma-desktop/po/de/kcm_recentFiles.po`
- **Purpose:** German localization for recent-files/activity-history retention and clearing KCM.
- **Important symbols/config:** `kactivitymanagerd_plugins_settings.kcfg` keys (`keepHistoryFor`, `whatToRemember`, allow/block app lists), clear-history scopes/time windows.
- **Dependencies:** Activity Manager resource scoring plugin, Qt Widgets UI (`RecentFiles.ui`).
- **Integration role:** Privacy/history retention policy front-end.
- **Risks:** Time-window actions (“last hour/day/everything”) are destructive and must be unmistakable.
- **Study notes:** Older PO revision than POT date suggests potential untranslated/new-string drift risk.

## `sources/desktop/plasma-desktop/po/de/kcm_smserver.po`
- **Purpose:** German localization for session management KCM (logout confirmation, restore behavior, firmware reboot entry).
- **Important symbols/config:** `smserversettings.kcfg` (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), session-restore mode radios, ignored apps format guidance.
- **Dependencies:** Plasma session manager, launcher integration for manual “Save Session”, firmware reboot request capability.
- **Integration role:** Controls startup restoration semantics and shutdown UX.
- **Risks:** Ambiguous app-exclusion syntax could cause unwanted autostarts; firmware entry messaging must match platform capability.
- **Study notes:** Clear separation of automatic restore, manual save-restore, and empty-session modes.

## `sources/desktop/plasma-desktop/po/de/kcm_solid_actions.po`
- **Purpose:** German localization for Solid device actions editor (custom actions triggered by device predicates).
- **Important symbols/config:** Predicate editor terms (property/content/interface matches), command macro placeholders (`%f`, `%d`, `%i`), add/edit/remove action UI.
- **Dependencies:** Solid device interfaces, Qt Widgets UIs (`ActionEditor.ui`, `SolidActions.ui`), desktop file generator tool.
- **Integration role:** Advanced rule-based device action customization.
- **Risks:** Highly technical wording; mistranslating predicate logic (“conjunction/disjunction”) can invert behavior understanding.
- **Study notes:** PO appears comparatively stale (old revision date) against newer POT, so coverage/completeness should be verified.

## `sources/desktop/plasma-desktop/po/de/kcm_splashscreen.po`
- **Purpose:** German localization for splash screen theme KCM.
- **Important symbols/config:** “None” mode, preview/remove actions, deletion constraints (active/system-installed themes), current theme key in `splashscreensettings.kcfg`.
- **Dependencies:** Theme discovery/install (`Get New…`), splash preview runtime path.
- **Integration role:** User-facing startup animation/theme selection.
- **Risks:** Deletion guard strings are important to prevent misunderstanding around immutable/system themes.
- **Study notes:** Compact module with straightforward state/action vocabulary; low complexity but high visibility during startup.

