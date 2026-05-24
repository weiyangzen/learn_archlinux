# Research: sources/desktop/plasma-desktop/po/gl/kcm_device_automounter.po

Source group: `group-012068-7dc9865bdb23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/gl/kaccess.po`
- **Purpose:** Galician localization for `kaccess` (keyboard accessibility daemon/tool), especially AccessX state changes, confirmations, and notifications.
- **Important symbols/config:** Standard PO header (`Project-Id-Version: kaccess`, `Plural-Forms: nplurals=2; plural=n != 1;`), many `%1..%4` placeholders in activation/deactivation dialogs, rich `msgctxt` use for translator clarity.
- **Dependencies:** Bound to source strings in `kaccess.cpp`/`main.cpp`; consumed by KDE i18n runtime (`kde-format`, gettext PO pipeline).
- **Integration role:** Supplies end-user text for modifier key state announcements, gesture-triggered accessibility toggles, and screen-reader toggle action naming.
- **Risks:** Old `#~` obsolete entries show major UI evolution; mismatch risk if placeholders/order are edited incorrectly. Some wording differences across similar messages may cause UX inconsistency.
- **Study notes:** Compare this PO against current `kaccess.cpp` logic around AccessX gesture decision trees and confirm all active branches have non-fuzzy translations.

## `sources/desktop/plasma-desktop/po/gl/kcm_access.po`
- **Purpose:** Localization for the Accessibility KCM (QML + config-backed options for bell, keyboard filters, mouse keys, screen reader, zoom, invert, shake pointer, colorblindness correction).
- **Important symbols/config:** Extensive `.kcfg` entry labels (e.g., `StickyKeys`, `SlowKeysDelay`, `Zoom`, `ShakeCursor`), QML UI strings, pluralized value suffixes (`%1 ms`, `%1 min`), many `@option/@label/@info` contexts.
- **Dependencies:** Strings map to `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, and `ui/*.qml`; Orca integration messages indicate dependency on gsettings + external `orca --setup`.
- **Integration role:** Front-end text layer for almost all Plasma accessibility feature toggles and explanations.
- **Risks:** Multiple `fuzzy` markers and some empty `msgstr` entries imply incomplete localization coverage; accessibility text quality directly affects usability for target users.
- **Study notes:** Prioritize reviewing fuzzy/empty translations in new modules (colorblindness, shake pointer, zoom tracking descriptions) and verify consistency between “cursor/pointer” terminology transitions.

## `sources/desktop/plasma-desktop/po/gl/kcm_activities.po`
- **Purpose:** Galician translation for Activities KCM (create/edit/delete activities and per-activity behavior controls).
- **Important symbols/config:** Activity editor labels (`Icon`, `Name`, `Description`), runtime prompts for deletion, options for tracking and power/screen behavior while in an activity.
- **Dependencies:** References `activityconfig.cpp` and `ui/ActivityEditor.qml`, `ui/main.qml`.
- **Integration role:** Provides the visible language for activity lifecycle operations and permissions-like toggles.
- **Risks:** Presence of fuzzy entries suggests newer wording (“Activity Manager”, grouped checkbox headings) may be unstable or partially reviewed.
- **Study notes:** Check historical `#~` strings to understand removed privacy/history controls and ensure new simplified UI still conveys privacy implications clearly.

## `sources/desktop/plasma-desktop/po/gl/kcm_baloofile.po`
- **Purpose:** Localization for File Search indexing KCM (Baloo indexer control and scope selection).
- **Important symbols/config:** Toggle actions (`Pause/Resume Indexer`), destructive confirmation for deleting index data with `%1` size placeholder, indexing scope radios (none/names/names+contents), include/exclude folder dialogs.
- **Dependencies:** QML-only references (`ui/main.qml`) tied to Baloo backend state and progress reporting.
- **Integration role:** User-facing control point for metadata indexing behavior across KRunner and KDE apps.
- **Risks:** Several fuzzy strings in high-impact warnings/actions; translation ambiguity around “media(s)”/scope can affect user decisions about disabling indexing.
- **Study notes:** Verify consistency of “indexar/indexación” terminology and ensure destructive action wording is unmistakable.

## `sources/desktop/plasma-desktop/po/gl/kcm_desktoppaths.po`
- **Purpose:** Translation for standard user directories/path settings KCM (Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** Field labels and descriptive tooltips for each XDG-like folder, plus new “Projects folder” entry.
- **Dependencies:** `ui/main.qml`, reusable `ui/UrlRequester.qml` action label.
- **Integration role:** Text surface for mapping user-visible folder roles to filesystem locations.
- **Risks:** New “Projects folder” appears fuzzy; minor wording errors in tooltips can confuse default-save location semantics.
- **Study notes:** Compare terminology with other KDE modules handling paths to keep “cartafol/ruta/localización” usage consistent.

## `sources/desktop/plasma-desktop/po/gl/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount KCM.
- **Important symbols/config:** Device list behavior descriptions, “Forget Device”, unknown-device auto-mount policy (`kcfg_AutomountUnknownDevices`), per-device “On Login/On Attach” statuses.
- **Dependencies:** Mixed Qt Designer UI (`DeviceAutomounterKCM.ui`) and C++ model (`DeviceModel.cpp`).
- **Integration role:** Governs explanatory and state text for global + per-device automount policies.
- **Risks:** Long policy explanations are complex; mistranslation can invert security/privacy meaning (remembered vs unknown devices).
- **Study notes:** Validate clarity of “remembered/familiar devices” concept and confirm singular/plural wording matches list-level behavior.

## `sources/desktop/plasma-desktop/po/gl/kcm_gamecontroller.po`
- **Purpose:** Translation for game controller KCM (device info, button/axis live state, desktop-input mode).
- **Important symbols/config:** Device type/controller type enums in `device.cpp`, button names (“A button”, “Guide button”), connection type labels, QML warnings and placeholders.
- **Dependencies:** `axesmodel.cpp`, `buttonmodel.cpp`, `device.cpp`, `devicemodel.cpp`, `ui/main.qml`.
- **Integration role:** Provides diagnostics and configuration labels for controller integration in Plasma/non-game apps.
- **Risks:** Many untranslated empty `msgstr` entries remain, especially new device/button enums; this leaves mixed-language UI.
- **Study notes:** Prioritize filling untranslated hardware taxonomy strings and verify consistency with SDL/libinput naming familiar to users.

## `sources/desktop/plasma-desktop/po/gl/kcm_kded.po`
- **Purpose:** Localization for Background Services (kded6) manager KCM.
- **Important symbols/config:** Start/stop failure messages, save-notify error to kded6, filter categories (“All/Running/Not Running”), startup autoload toggles.
- **Dependencies:** `kcmkded.cpp` backend operations + `ui/main.qml`.
- **Integration role:** Bridges service control actions with user-readable operational status.
- **Risks:** Critical error strings must be precise; a typo in “saved changed” source indicates upstream wording issue that propagates.
- **Study notes:** Check whether translated inline statuses distinguish transient restart effects vs permanent service state.

## `sources/desktop/plasma-desktop/po/gl/kcm_keyboard.po`
- **Purpose:** Keyboard KCM localization for layouts, model, repeat rate/delay, switching behavior, shortcuts, and preview.
- **Important symbols/config:** Action names in `bindings.cpp`, keyboard model formatting (`%1 | %2`), preview error text from `tastenbrett`, extensive QML labels for desktop and phone UIs.
- **Dependencies:** C++ (`bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`) + QML (`main.qml`, `main_phone.qml`, `Switching.qml`, etc.).
- **Integration role:** Core text layer for keyboard hardware/layout policy and switching UX in Plasma.
- **Risks:** Mixed legacy/new shortcut models can confuse if terms are inconsistent; fuzzy entries around dialog/window titles may reduce polish.
- **Study notes:** Audit consistency for “disposición/layout” and shortcut terminology across desktop/phone forms and legacy sections.

## `sources/desktop/plasma-desktop/po/gl/kcm_keys.po`
- **Purpose:** Translation for global shortcuts KCM (applications, commands/scripts, system services, common actions, import/export schemes).
- **Important symbols/config:** Conflict-resolution prompts with `<shortcut>/<application>/<interface>` markup, export/import dialog strings (`*.kksrc`), custom command editor labels.
- **Dependencies:** `globalaccelmodel`, `kcm_keys.cpp`, and QML delegate/editor views.
- **Integration role:** User-facing layer for defining, resolving, exporting, and restoring shortcut assignments.
- **Risks:** Conflict dialogs are high-stakes; placeholder/tag mishandling can break readability. Some new strings are fuzzy/empty (undo deletion flow).
- **Study notes:** Validate all shortcut-capture and accessibility labels in `ShortcutActionDelegate.qml`, especially for screen-reader clarity.

## `sources/desktop/plasma-desktop/po/gl/kcm_krunnersettings.po`
- **Purpose:** Localization for KRunner behavior settings (screen position, history mode, plugin access).
- **Important symbols/config:** Radio groups for top/center placement and history policy (disabled/suggestions/auto-complete), activity-scoped clear-history actions.
- **Dependencies:** `ui/main.qml` only in snippet; links to plugin configuration path.
- **Integration role:** Text for lightweight KRunner preference controls distinct from plugin management KCM.
- **Risks:** Older revision date vs newer POT may mean untranslated newer strings elsewhere; fuzzy markers indicate recent context relabeling.
- **Study notes:** Cross-check term consistency with `kcm_plasmasearch.po` to avoid duplicate-but-different phrasing for plugin configuration.

## `sources/desktop/plasma-desktop/po/gl/kcm_landingpage.po`
- **Purpose:** Localization for System Settings landing page quick controls (theme, animation speed, click behavior, shortcuts to common pages).
- **Important symbols/config:** KCFG keys for look-and-feel auto switching, single-click behavior, animation factor; QML controls for automatic day/night theme switching.
- **Dependencies:** `landingpage_kdeglobalssettings.kcfg`, `ui/LookAndFeelBox.qml`, `ui/main.qml`.
- **Integration role:** First-touch UX text for common appearance/behavior toggles.
- **Risks:** Multiple empty translations for new automatic theme features; high visibility means untranslated strings are noticeable.
- **Study notes:** Ensure translations of “global theme/look and feel” stay aligned with other Plasma theme KCM wording.

## `sources/desktop/plasma-desktop/po/gl/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management plus KRunner plugin installer flows.
- **Important symbols/config:** Favorite/available plugin categories, toolbar actions, and extensive installer confirmation/error messages (scripts, PackageKit, zypper RPM paths).
- **Dependencies:** `plasmasearch/ui/main.qml`, `plasmasearch/kcm.h`, and `plugininstaller/*` C++ classes/dialogs.
- **Integration role:** Covers both normal plugin ranking/toggling and security-sensitive install/uninstall confirmations.
- **Risks:** Security messaging must be exact; mistranslation of “Accept Risk And Continue” and script warnings can mislead users.
- **Study notes:** Review consistency of risk terminology (“risco”, “fonte de confianza”) and ensure markup tags (`<nl/>`, `<message>`) are preserved.

## `sources/desktop/plasma-desktop/po/gl/kcm_recentFiles.po`
- **Purpose:** Translation for recent-files/activity-history retention KCM.
- **Important symbols/config:** KCFG entries (`keepHistoryFor`, `whatToRemember`, allow/block app lists), predefined “forget” intervals, retention unit pluralization.
- **Dependencies:** `kcm_recentFiles.cpp` and `ui/RecentFiles.ui`.
- **Integration role:** User control over activity tracking retention and selective app inclusion/exclusion.
- **Risks:** Policy wording directly impacts privacy expectations; must clearly distinguish “do not remember” vs selective remember modes.
- **Study notes:** Confirm consistency with Activities/privacy language used in `kcm_activities.po` and older deprecated strings.

## `sources/desktop/plasma-desktop/po/gl/kcm_smserver.po`
- **Purpose:** Localization for session management KCM (logout confirmation, session restore mode, ignored apps, firmware/UEFI restart entry).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), QML inline status for firmware setup request.
- **Dependencies:** `ui/main.qml` and backend that requests firmware setup on next reboot.
- **Integration role:** Text layer for session lifecycle policies and firmware boot option exposure.
- **Risks:** Firmware/UEFI wording must be unambiguous; mistranslation could cause unexpected reboot behavior perception.
- **Study notes:** Track terminology differences between “firmware setup screen” and “UEFI firmware settings” to keep user expectation clear.

## `sources/desktop/plasma-desktop/po/gl/kcm_solid_actions.po`
- **Purpose:** Translation for Solid device action editor KCM (device-condition predicates and command actions).
- **Important symbols/config:** Predicate parameter types (“Property Match”, conjunction/disjunction, interface match), command expansion tokens `%f/%d/%i`, validation/error messages.
- **Dependencies:** C++ (`ActionEditor`, `PredicateItem`, `SolidActions`, desktop-file generator) + Qt UI forms.
- **Integration role:** Enables localized authoring/debugging of automatic actions triggered by hardware/device properties.
- **Risks:** Technical strings are complex; incorrect translation of predicate semantics can cause wrong action matching logic by users configuring rules.
- **Study notes:** Preserve token docs exactly and verify translator choices for logic operators (AND/OR) remain mathematically clear.

## `sources/desktop/plasma-desktop/po/gl/kcm_splashscreen.po`
- **Purpose:** Localization for splash screen theme selection/removal/preview KCM.
- **Important symbols/config:** “None” special entry and explanatory text, deletion restrictions (active/system-installed themes), “Get New…” action.
- **Dependencies:** `kcm.cpp`, `splashscreensettings.kcfg`, `ui/main.qml`.
- **Integration role:** Controls user-visible splash-theme management text and preview status.
- **Risks:** Older PO revision date suggests drift risk with newer UI; fuzzy markers around action labels/tooltips.
- **Study notes:** Verify that delete/prevent-delete messages clearly differentiate active vs system-installed constraints.

## `sources/desktop/plasma-desktop/po/gl/kcm_tablet.po`
- **Purpose:** Localization for drawing-tablet KCM (display mapping, stylus behavior, pressure, calibration, pad/dial/button actions, tester).
- **Important symbols/config:** Orientation/mapping enums, action types in `ActionDialog.qml`, calibration workflow states, input sequence labels (mouse buttons, pen buttons, scroll wheel), tester event legend.
- **Dependencies:** `kcmtablet.cpp`, `inputsequence.cpp`, many QML tabs/dialogs (`DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`).
- **Integration role:** Comprehensive UX text for tablet configuration and live diagnostics in Plasma.
- **Risks:** New dial/ring features include fuzzy/empty translations; mixed singular/plural “None” contexts can cause inconsistent UI. Calibration warnings are safety-critical for usability.
- **Study notes:** Prioritize untranslated new strings (scroll wheel, dial speed/up/down labels, driver-managed-device notice) and verify consistent terminology for “pen/stylus/pointer/cursor.”

