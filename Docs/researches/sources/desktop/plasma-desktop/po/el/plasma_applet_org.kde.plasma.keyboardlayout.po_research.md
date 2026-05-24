# Research: sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.keyboardlayout.po

Source group: `group-012015-02e36bb93e46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/el/kcm_smserver.po`
- **Purpose:** Greek localization for Session Manager KCM (logout confirmation, session restore mode, firmware/UEFI reboot actions).
- **Important symbols/config:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`), UI contexts from `ui/main.qml`, placeholders `%1`, rich text tags (`<interface>`).
- **Dependencies:** KConfigXT (`.kcfg`), QML UI, KDE i18n context system (`msgctxt` with accessibility roles).
- **Integration role:** Supplies end-user strings for Plasma System Settings session behavior and firmware reboot UX.
- **Risks:** Multiple `#, fuzzy` entries and wording shifts (`UEFI firmware settings` vs `firmware setup screen`); placeholder/markup mistranslation risk; mix of active and obsolete legacy strings can confuse maintenance.
- **Study notes:** Validate `%1` preservation, punctuation consistency, and distinction between UEFI-specific vs generic firmware messages.

## `sources/desktop/plasma-desktop/po/el/kcm_solid_actions.po`
- **Purpose:** Greek localization for Solid device action editor (create/edit/remove device-triggered actions).
- **Important symbols/config:** Action editor UI labels, predicate logic strings (property match, conjunction/disjunction), command expansion tokens `%f/%d/%i`.
- **Dependencies:** C++ sources (`ActionEditor.cpp`, `PredicateItem.cpp`, `SolidActions.cpp`), Qt Designer `.ui` forms.
- **Integration role:** Enables localized authoring of device-condition rules and action commands in the Solid Actions KCM/tooling.
- **Risks:** Technical predicate semantics may be mistranslated; command-token help text must remain exact; several old obsolete strings indicate terminology churn.
- **Study notes:** Check consistency of “predicate/condition/requirement” terminology and ensure `%f/%d/%i` docs are unchanged semantically.

## `sources/desktop/plasma-desktop/po/el/kcm_splashscreen.po`
- **Purpose:** Greek localization for Splash Screen KCM (select, preview, remove splash themes).
- **Important symbols/config:** `splashscreensettings.kcfg` (`engine`, `theme`), UI actions like “Get New…”, preview/remove tooltips.
- **Dependencies:** `kcm.cpp`, QML (`ui/main.qml`), KNewStuff flow implied by “Get New…”.
- **Integration role:** Localized management of splash theme lifecycle.
- **Risks:** Several `fuzzy` entries; tooltip/action wording must clearly distinguish preview vs remove vs blocked remove conditions.
- **Study notes:** Verify deletion restriction messages (active theme vs system-installed) stay unambiguous.

## `sources/desktop/plasma-desktop/po/el/kcm_tablet.po`
- **Purpose:** Greek localization for drawing tablet KCM (display mapping, stylus, pad buttons/dials/rings, calibration, tester).
- **Important symbols/config:** Many action contexts (`@action:button`, `@option:radio`), input sequence labels, percent formats `%1%`, composite bindings `%1 && %2`.
- **Dependencies:** C++ (`inputsequence.cpp`, `kcmtablet.cpp`) + extensive QML tabs (`DisplayTab`, `StylusTab`, `PadTab`, `Calibration`, `Tester`).
- **Integration role:** User-facing strings for advanced tablet input routing and diagnostics.
- **Risks:** Untranslated/empty `msgstr` entries remain (e.g., some dial/scroll/pressure texts); heavy placeholder usage and technical terms (V120, tilt, calibration timeout) increase breakage risk.
- **Study notes:** Prioritize completeness sweep for blank/fuzzy entries and verify consistency between “button/ring/dial” terminology.

## `sources/desktop/plasma-desktop/po/el/kcm_touchpad.po`
- **Purpose:** Greek localization for touchpad KCM (device enablement, click/scroll behavior, tap/drag, backend errors).
- **Important symbols/config:** Backend error strings (`kwin_wayland`, `xlibbackend`), modern UI sentence-fragment contexts, latency warning (50ms).
- **Dependencies:** Backend-specific C++ plus QML controls in `ui/main.qml`.
- **Integration role:** Localized configuration and runtime error reporting for touchpad pointer devices.
- **Risks:** Many `fuzzy` entries due wording modernization; mixed “touchpad” vs generic “pointer device” messages can cause conceptual drift; long obsolete block may hide current term decisions.
- **Study notes:** Check consistency of “pointer device” vs “touchpad” in Greek and ensure sentence-fragment contexts read naturally.

## `sources/desktop/plasma-desktop/po/el/kcm_touchscreen.po`
- **Purpose:** Greek localization for touchscreen KCM (device enable/disable and display mapping).
- **Important symbols/config:** `Automatic`, display geometry format `%1 - (%2,%3 %4×%5)`, placeholder guidance for no devices.
- **Dependencies:** `kcmtouchscreen.cpp`, QML main view.
- **Integration role:** Minimal but essential strings for touchscreen target-display routing.
- **Risks:** Several fuzzy entries; concise UI labels must remain clear in constrained layouts.
- **Study notes:** Validate capitalization/terminology for “touchscreen” vs “external touchscreen”.

## `sources/desktop/plasma-desktop/po/el/kcm_workspace.po`
- **Purpose:** Greek localization for workspace behavior KCM (Plasma tooltips/OSD, scrolling/clicking behavior, drag-and-drop defaults, tablet mode).
- **Important symbols/config:** Multiple `.kcfg` domains: `kdeglobals`, `kwinsettings`, `plasmasettings`; middle-click paste restart notice; shortcut-rich help text.
- **Dependencies:** QML UI + KConfigXT settings files across KDE/Wayland/Plasma groups.
- **Integration role:** Central localization for cross-desktop interaction defaults.
- **Risks:** Many fuzzy or blank newer strings; mixed legacy “Touch Mode” terminology replaced by “Tablet Mode” needs strict consistency.
- **Study notes:** Reconcile older phrasing in obsolete entries with new tablet-mode semantics and verify all shortcut markup survives translation.

## `sources/desktop/plasma-desktop/po/el/kcmkclock.po`
- **Purpose:** Greek localization for Date & Time KCM (set time/date/timezone, NTP errors).
- **Important symbols/config:** `dateandtime.ui` tabs, privileged-operation error messages from `main.cpp`.
- **Dependencies:** Qt UI, backend actions for NTP/timezone/time setting.
- **Integration role:** Localization for system clock administration workflow.
- **Risks:** Security/privilege guidance text is long and critical; mistranslation can mislead on admin rights; legacy obsolete NTP server strings show historical behavior changes.
- **Study notes:** Ensure admin/root requirement wording remains precise and user-actionable.

## `sources/desktop/plasma-desktop/po/el/kcmmouse.po`
- **Purpose:** Greek localization for mouse KCM (device selection, buttons, pointer speed/acceleration, scrolling, extra-button bindings).
- **Important symbols/config:** Dynamic extra-button binding flow, backend error messages, “middle-button drag to scroll” warning.
- **Dependencies:** Wayland backend C++, QML pages (`main.qml`, `bindings.qml`).
- **Integration role:** Localized pointer-device configuration plus advanced mouse-button keybinding UI.
- **Risks:** Some strings awkwardly punctuated/capitalized in Greek; fuzzy entries and older obsolete content may cause inconsistency with touchpad KCM terminology.
- **Study notes:** Align shared terms with `kcm_touchpad.po` (“pointer device”, acceleration, scrolling speed) for cross-KCM coherence.

## `sources/desktop/plasma-desktop/po/el/kcmqtquicksettings.po`
- **Purpose:** Greek localization for QtQuick rendering settings KCM used by Plasma.
- **Important symbols/config:** Scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop (`Basic/Threaded`), force GL core profile.
- **Dependencies:** `.ui` form bound to KConfig keys (likely runtime Qt scenegraph env/config).
- **Integration role:** Exposes low-level rendering toggles to users.
- **Risks:** Warning text indicates high break potential; mistranslation of technical options can lead to unusable desktop.
- **Study notes:** Keep terminology exact (backend vs render loop vs GL core profile) and prioritize clarity over literal phrasing.

## `sources/desktop/plasma-desktop/po/el/knetattach.po`
- **Purpose:** Greek localization for Network Folder Wizard (WebDAV, SSH/FISH, FTP, SMB attachment).
- **Important symbols/config:** Protocol-specific instruction text, connect/save buttons, wizard page labels.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, KIO network protocols.
- **Integration role:** Localized guided setup for remote folder shortcuts/connections.
- **Risks:** Protocol names and secure-connection wording must remain technically correct; parameter prompts (server/port/folder/user/protocol/encoding) must be unambiguous.
- **Study notes:** Verify protocol labels match actual supported schemes and that “Save & Connect” behavior is clearly communicated.

## `sources/desktop/plasma-desktop/po/el/org.kde.plasma.emojier.po`
- **Purpose:** Greek localization for Emoji Selector applet/app.
- **Important symbols/config:** Category labels, skin tone menu entries, variant selection, copy actions, recent-history behavior.
- **Dependencies:** C++ app entry + QML category/selector pages.
- **Integration role:** Provides localized emoji browsing/search/copy interactions.
- **Risks:** Many untranslated empty strings (skin-tone labels, variant prompts, placeholders) reduce UX completeness.
- **Study notes:** Complete blank entries first; preserve emoji glyph + text pairing in tone menus.

## `sources/desktop/plasma-desktop/po/el/plasma-desktop-sddm-theme.po`
- **Purpose:** Greek localization for Plasma SDDM login theme.
- **Important symbols/config:** Login placeholders, power actions, session/user list toggles, virtual keyboard, caps-lock/login-failed statuses.
- **Dependencies:** QML theme files (`Main.qml`, `Login.qml`, button components), SDDM action set.
- **Integration role:** End-user authentication-screen localization.
- **Risks:** Authentication/power action clarity is high-stakes; some fuzzy entries and blank `Hibernate` translation.
- **Study notes:** Ensure accessibility contexts (“@action:button Accessible name”) remain natural and distinct from visible labels.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Greek localization for desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), folder model actions (refresh, trash, paste, properties), sorting/view menu options.
- **Dependencies:** QML config/UI + C++ folder plugin model/menu classes.
- **Integration role:** Localizes desktop icon/folder behavior, filtering, previews, and interaction menus.
- **Risks:** Large surface area + many contextual fragments; some new strings blank/fuzzy (e.g., link-target notification titles/bodies) can degrade diagnostics.
- **Study notes:** Verify consistency between config dialog labels and runtime context-menu labels for same concepts.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.panel.po`
- **Purpose:** Greek localization for panel applet edit overlay actions.
- **Important symbols/config:** Widget context menu actions (`Remove`, `Configure`, `Show Alternatives`), spacer controls (`width`, `Flexible size`), panel edit entrypoint.
- **Dependencies:** QML panel overlay/main.
- **Integration role:** Localized panel customization workflow.
- **Risks:** Sparse file but critical edit-mode controls; ambiguous spacer phrasing can confuse layout editing.
- **Study notes:** Ensure “Flexible size” is translated consistently with other spacer UI in Plasma.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Greek localization for keyboard layout applet config.
- **Important symbols/config:** Display style choice (codes vs flags), no-flag placeholder, layouts configuration button.
- **Dependencies:** QML config pages and `kcm_keyboard` integration.
- **Integration role:** Localized settings for tray keyboard-layout indicator appearance.
- **Risks:** Fuzzy entries in key labels; very short strings need compact, clear wording.
- **Study notes:** Keep placeholder terse and ensure “Configure…” implies opening external KCM.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Greek localization for Kicker application menu applet.
- **Important symbols/config:** Favorites/activity actions in `tools.js`, config options for category visibility/sorting/search behavior/dark appearance, “New!” app badges.
- **Dependencies:** QML menu/dashboard representations and JS helpers.
- **Integration role:** Localized launcher menu navigation, search, and personalization.
- **Risks:** Multiple fuzzy/blank newer strings (especially accessibility descriptors, “No matches”, dark mode hints); consistency with Kickoff strings is important.
- **Study notes:** Cross-check duplicated concepts with Kickoff PO to avoid divergent Greek terminology in parallel launchers.

## `sources/desktop/plasma-desktop/po/el/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Greek localization for Kickoff application launcher applet.
- **Important symbols/config:** Favorites/activity actions, icon/label customization, list/grid display modes, sidebar position, power/session button groups, newly-installed badges.
- **Dependencies:** QML components (`ConfigGeneral`, `Header`, `Footer`, delegates/pages) + JS tools.
- **Integration role:** Localized primary application launcher UX for many Plasma setups.
- **Risks:** Mix of translated, fuzzy, and blank entries in high-visibility UI; sentence-fragment contexts are easy to mistrender in Greek.
- **Study notes:** Harmonize with Kicker for shared actions (“Add to Favorites”, search states, new-app badges) and validate accessibility/help text completeness.

