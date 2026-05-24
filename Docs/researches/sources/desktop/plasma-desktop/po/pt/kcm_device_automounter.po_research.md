# Research: sources/desktop/plasma-desktop/po/pt/kcm_device_automounter.po

Source group: `group-012190-ad6cc7de4b24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/pt/kaccess.po`
- **Purpose:** Portuguese (`pt`) localization for the `kaccess` accessibility helper (AccessX, modifier/lock key state announcements, activation dialogs).
- **Important symbols/config:** Rich `kaccess.cpp` message set with `%1..%4` placeholders; accelerator markers (`&`); plural rule `nplurals=2`.
- **Dependencies:** KDE i18n/gettext pipeline; strings consumed by `kaccess.cpp` and `main.cpp`.
- **Integration role:** Supplies runtime notifications, confirmation prompts, and shortcut category labels for accessibility behavior changes.
- **Risks:** Placeholder/order mistakes in multi-item activation/deactivation prompts; consistency of key names (`AltGraph`, `Meta`, `Super`, etc.); accessibility wording drift vs KCM text.

### `sources/desktop/plasma-desktop/po/pt/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM UI (QML + `.kcfg` labels + backend errors).
- **Important symbols/config:** Many config-entry labels (`kcmaccessibility*.kcfg`), extensive QML option text, Orca integration errors, Wayland/X11 capability hints.
- **Dependencies:** KCM backend (`kcmaccess.cpp`), QML pages under `ui/`, KWin effects/options, screen reader tooling (`orca`, `gsettings`).
- **Integration role:** Primary translated UI for configuring accessibility effects, keyboard filters, mouse keys, zoom/magnifier, and notifications.
- **Risks:** One active untranslated string: **“Sharpen screen content while zoomed in”** has empty `msgstr`; high risk for inconsistent terminology across many subpages.

### `sources/desktop/plasma-desktop/po/pt/kcm_activities.po`
- **Purpose:** Localization for Activities configuration/editor.
- **Important symbols/config:** Activity create/edit/delete flows; permission toggles (tracking, screen power, suspend); per-activity shortcut label.
- **Dependencies:** `activityconfig.cpp`, QML editors (`ui/ActivityEditor.qml`, `ui/main.qml`).
- **Integration role:** User-facing strings for lifecycle and behavior of Plasma Activities.
- **Risks:** Privacy/tracking wording must stay precise; deletion confirmation `%1` must remain intact.

### `sources/desktop/plasma-desktop/po/pt/kcm_baloofile.po`
- **Purpose:** Localization for file indexing/search KCM (Baloo-facing UI).
- **Important symbols/config:** Indexer pause/resume, index data deletion warning with `%1` freed space, indexing scope modes, include/exclude locations.
- **Dependencies:** QML UI (`ui/main.qml`), Baloo indexer state/progress reporting.
- **Integration role:** Governs translated controls for search/index behavior used across KRunner/launchers/KDE apps.
- **Risks:** Safety messaging is high-impact (data deletion/rebuild cost); status strings must map clearly to indexed/not indexed states.

### `sources/desktop/plasma-desktop/po/pt/kcm_desktoppaths.po`
- **Purpose:** Localization for standard user-folder paths KCM.
- **Important symbols/config:** Labels/tooltips for desktop/documents/downloads/media/public/templates/projects folders.
- **Dependencies:** QML UI (`ui/main.qml`, `ui/UrlRequester.qml`).
- **Integration role:** Translates path-role semantics shown when remapping XDG-like directories.
- **Risks:** Active **fuzzy** entries for “Projects folder” and its tooltip; these should be reviewed before release.

### `sources/desktop/plasma-desktop/po/pt/kcm_device_automounter.po`
- **Purpose:** Localization for removable-media automount policy KCM.
- **Important symbols/config:** Global automount policy text, remembered/unknown device logic, per-device flags (“On Login”, “On Attach”), UDI tooltip.
- **Dependencies:** Qt Widgets UI (`DeviceAutomounterKCM.ui`), `DeviceModel.cpp`.
- **Integration role:** Strings for per-device and global automount behavior explanation/control.
- **Risks:** Long explanatory text must remain unambiguous; login vs attach semantics are easy to mistranslate.

### `sources/desktop/plasma-desktop/po/pt/kcm_kded.po`
- **Purpose:** Localization for background services manager KCM (`kded6` services).
- **Important symbols/config:** Start/stop failure messages, running-state filters, startup/load-on-demand sections, service toggle actions.
- **Dependencies:** `kcmkded.cpp`, QML `ui/main.qml`, kded service manager signaling.
- **Integration role:** User-visible management of service lifecycle and startup policy.
- **Risks:** Error message clarity matters for debugging; upstream typo string (“saved changed”) is preserved and may look odd in translation context.

### `sources/desktop/plasma-desktop/po/pt/kcm_keyboard.po`
- **Purpose:** Localization for keyboard model/layout/switching KCM and preview utility.
- **Important symbols/config:** Layout switching shortcuts/actions, model names, repeat settings, spare layouts, legacy X11 shortcuts, phone UI variants.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, QML dialogs/pages, `tastenbrett`.
- **Integration role:** Central translated UI for keyboard hardware/profile/layout behavior.
- **Risks:** Heavy shortcut terminology and policy options (`global/desktop/app/window`) require consistency; placeholder-rich preview/error text needs careful maintenance.

### `sources/desktop/plasma-desktop/po/pt/kcm_keys.po`
- **Purpose:** Localization for global shortcuts KCM (applications/commands/system/common actions).
- **Important symbols/config:** Import/export `.kksrc`, conflict resolution dialogs, add/edit command flow, per-action shortcut editing states.
- **Dependencies:** `globalaccelmodel`, `kcm_keys.cpp`, QML delegates/dialogs.
- **Integration role:** Translates core global-accelerator management workflows.
- **Risks:** Conflict dialogs include structured markup (`<shortcut>`, `<interface>`, `<application>`, `<nl/>`); formatting loss can break readability/accessibility.

### `sources/desktop/plasma-desktop/po/pt/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (position/history/plugins entry point).
- **Important symbols/config:** Position choices, history modes, clear-history menu scoping by activity, plugin-config launch action.
- **Dependencies:** QML `ui/main.qml`, KRunner history and activity-aware logic.
- **Integration role:** User-facing strings for KRunner UX preferences.
- **Risks:** History mode distinctions (“suggestions” vs “auto-complete”) should remain crisp and non-overlapping.

### `sources/desktop/plasma-desktop/po/pt/kcm_landingpage.po`
- **Purpose:** Localization for the quick settings/landing page KCM (theme, behavior shortcuts).
- **Important symbols/config:** `.kcfg` keys for color scheme, single-click behavior, auto look-and-feel switching, animation duration.
- **Dependencies:** QML `ui/main.qml`, `LookAndFeelBox.qml`, KDE globals settings.
- **Integration role:** Presents a condensed entry page to major appearance/behavior settings.
- **Risks:** Day/night auto-theme tooltip (`%1/%2`) must preserve variable order and quote style.

### `sources/desktop/plasma-desktop/po/pt/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and plugin installer flows.
- **Important symbols/config:** Favorite/available plugin sections, KRunner config entry, “Get New Plugins”, installer/uninstaller confirmation/security dialogs.
- **Dependencies:** `plasmasearch` QML/KCM, `plugininstaller/*` jobs/dialogs, PackageKit/script install paths.
- **Integration role:** Controls discovery/prioritization and trust UX for search plugins.
- **Risks:** Security-sensitive prompts must stay explicit; install/uninstall command guidance and failure paths are high impact.

### `sources/desktop/plasma-desktop/po/pt/kcm_recentFiles.po`
- **Purpose:** Localization for recent-files/activity-history retention KCM.
- **Important symbols/config:** Retention duration labels (“Forever”, monthly suffixes), forgetting time windows, app allow/block scope.
- **Dependencies:** `kcm_recentFiles.cpp`, Qt Widgets `ui/RecentFiles.ui`, `kactivitymanagerd` plugin settings keys.
- **Integration role:** Translated control plane for history retention and purge behavior.
- **Risks:** Time-window phrasing must align with actual deletion scope; application include/exclude semantics should remain clear.

### `sources/desktop/plasma-desktop/po/pt/kcm_smserver.po`
- **Purpose:** Localization for Session Manager KCM (logout/session restore/firmware restart behavior).
- **Important symbols/config:** Restore modes, ignored-app identifier syntax examples, firmware/UEFI restart scheduling status.
- **Dependencies:** `smserversettings.kcfg`, QML `ui/main.qml`.
- **Integration role:** Exposes session restoration strategy and restart-to-firmware control text.
- **Risks:** Technical guidance for ignored app identifiers (desktop IDs vs executables) must remain exact to avoid misconfiguration.

### `sources/desktop/plasma-desktop/po/pt/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (predicate-based action rules).
- **Important symbols/config:** Predicate types (“Property Match”, conjunction/disjunction), command token docs (`%f`, `%d`, `%i`), validity errors.
- **Dependencies:** `ActionEditor.*`, `PredicateItem.cpp`, `SolidActions.*`, Qt Widgets UI forms.
- **Integration role:** Translated authoring UI for automations tied to device properties/interfaces.
- **Risks:** Parameter-token documentation is behavior-critical; invalid-condition diagnostics should stay precise.

### `sources/desktop/plasma-desktop/po/pt/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme KCM.
- **Important symbols/config:** “None” pseudo-theme, preview/remove actions, deletion constraints (active/system themes).
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, QML `ui/main.qml`.
- **Integration role:** Provides user-visible controls for splash theme selection lifecycle.
- **Risks:** Distinguishing removable vs non-removable themes should remain explicit to reduce confusion.

### `sources/desktop/plasma-desktop/po/pt/kcm_tablet.po`
- **Purpose:** Localization for drawing tablet KCM (display mapping, stylus/pad actions, calibration, testing).
- **Important symbols/config:** Action mapping modes, orientation/mapping strategies, pressure curve/range labels, calibration countdown, tester event log formats.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, many QML tabs/dialogs (`ActionDialog`, `StylusTab`, `PadTab`, `Calibration`, `Tester`).
- **Integration role:** Full translated control surface for tablet hardware behavior and diagnostics.
- **Risks:** Dense technical UI with many mode distinctions; event-format placeholders (`X=%1`, `P=%3%`, etc.) and `%`/unit strings must remain exact.

### `sources/desktop/plasma-desktop/po/pt/kcm_touchpad.po`
- **Purpose:** Localization for touchpad/pointer-device configuration KCM.
- **Important symbols/config:** Backend errors (Wayland/X11), device hotplug status, pointer speed/acceleration, scrolling and tap gestures.
- **Dependencies:** Backends (`kwin_wayland`, `x11`), `kcm.cpp`, QML `ui/main.qml`.
- **Integration role:** Translated UI for per-device touchpad behavior and gestures.
- **Risks:** Active untranslated source-visible string in `kcm.cpp` (“Not able to select appropriate backend”) indicates incomplete localization path; terminology shifted from “touchpad” to generic “pointer device” in several runtime errors and should be consistency-checked.

### `sources/desktop/plasma-desktop/po/pt/kcm_touchscreen.po`
- **Purpose:** Localization for touchscreen-to-display mapping KCM.
- **Important symbols/config:** Device selector, enabled state, target display assignment, “Automatic”.
- **Dependencies:** `kcmtouchscreen.cpp`, QML `ui/main.qml`.
- **Integration role:** Minimal UI translation for touchscreen routing.
- **Risks:** Small file but high functional clarity requirement; mapping labels must stay concise and unambiguous.

### `sources/desktop/plasma-desktop/po/pt/kcm_workspace.po`
- **Purpose:** Localization for workspace interaction defaults (clicking, scrolling, drag-and-drop, tablet mode, Plasma tooltips/OSD).
- **Important symbols/config:** Multiple `.kcfg` groups (`KDE`, `Input`, `Wayland`, `PlasmaToolTips`, `OSD`), behavior radio groups, restart-required notice.
- **Dependencies:** QML `ui/main.qml`, `workspaceoptions_*settings.kcfg`.
- **Integration role:** Central UX behavior policy text across Plasma workspace.
- **Risks:** One active untranslated entry: **“In Tablet Mode, the virtual keyboard will appear when needed.”** has empty `msgstr`; recent Touch→Tablet terminology changes need consistency review.

### `sources/desktop/plasma-desktop/po/pt/kcmkclock.po`
- **Purpose:** Localization for date/time/timezone KCM.
- **Important symbols/config:** Auto date/time toggle, date picker help, timezone tab label, NTP/time/timezone failure messages.
- **Dependencies:** `dateandtime.ui`, `dtime.cpp`, `main.cpp`.
- **Integration role:** Translates system time management UX and privileged-operation failure feedback.
- **Risks:** Admin/root explanatory text is long and critical; failure strings should remain direct for troubleshooting.

### `sources/desktop/plasma-desktop/po/pt/kcmmouse.po`
- **Purpose:** Localization for mouse/pointer-device settings KCM, including extra button bindings.
- **Important symbols/config:** Backend/load/save/hotplug errors, extra-button binding dialog flow, pointer speed/acceleration, scrolling modes.
- **Dependencies:** Wayland backend, `kcm.cpp`, QML (`ui/main.qml`, `ui/bindings.qml`).
- **Integration role:** User-facing translation for mouse configuration and custom button-to-key mappings.
- **Risks:** Active untranslated target: **“Enable pointer acceleration”** remains English in `msgstr`; also one disconnect status appears semantically duplicated (“No other devices found” text).

