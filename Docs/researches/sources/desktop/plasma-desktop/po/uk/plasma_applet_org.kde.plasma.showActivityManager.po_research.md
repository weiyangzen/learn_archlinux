# Research: sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012358-4780cb4d8ba7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/uk/kcm_tablet.po`
- **Purpose:** Ukrainian localization for the Drawing Tablet KCM (device mapping, stylus/pad actions, calibration, tester).
- **Important symbols/config:** Heavy use of `msgctxt` for UI disambiguation; many `%1` placeholders; plural logic in header (`nplurals=4`); source refs span `inputsequence.cpp`, `kcmtablet.cpp`, and multiple `ui/*.qml`.
- **Dependencies:** KI18n/Gettext pipeline, tablet KCM backend logic, QML UI components.
- **Integration role:** Supplies runtime UI text for tablet settings in Plasma System Settings.
- **Risks:** Placeholder/order mismatches (`%1…%5`), technical-action wording drift (“dial/ring”, pen buttons), and stale `#~` obsolete strings signaling upstream churn.
- **Study notes:** Validate consistency of action terms across Button/Pad/Stylus tabs and confirm calibration-state strings remain semantically distinct.

## `sources/desktop/plasma-desktop/po/uk/kcm_touchpad.po`
- **Purpose:** Ukrainian translations for touchpad configuration, including backend/device errors and gesture/click/scroll options.
- **Important symbols/config:** Backend error strings (`xlibbackend`, `kwin_wayland`), rich QML option text, and extensive obsolete history (`#~`) from older UX/driver models.
- **Dependencies:** Touchpad KCM backends (X11/Wayland), input stack, KI18n.
- **Integration role:** Localized UX for touchpad controls and failure states in System Settings.
- **Risks:** Semantic overlap with mouse KCM terms can cause inconsistency; outdated obsolete strings may mislead maintainers during merges.
- **Study notes:** Cross-compare shared wording with `kcmmouse.po` (“pointer speed”, acceleration, middle-click emulation) to keep terminology aligned.

## `sources/desktop/plasma-desktop/po/uk/kcm_touchscreen.po`
- **Purpose:** Minimal touchscreen KCM localization (device presence, enable toggle, target display mapping).
- **Important symbols/config:** Core strings: “Automatic”, `%1 - (%2,%3 %4×%5)` model-display format, and main QML device/target labels.
- **Dependencies:** Touchscreen KCM UI and display mapping backend.
- **Integration role:** Provides Ukrainian strings for touchscreen assignment to displays.
- **Risks:** Small catalog means any upstream UI expansion can quickly create untranslated gaps.
- **Study notes:** Keep “target display” wording consistent with tablet/display-related KCMs.

## `sources/desktop/plasma-desktop/po/uk/kcm_workspace.po`
- **Purpose:** Localization for global workspace behavior (click/scroll/drag-drop/tablet mode/Plasma tips & OSD).
- **Important symbols/config:** Mix of QML UI text plus KConfig schema labels from `workspaceoptions_*.kcfg`; includes pluralized `%1 ms`.
- **Dependencies:** KConfig-driven settings (`kdeglobals`, `kwinsettings`, `plasmasettings`), Plasma shell behavior.
- **Integration role:** Human-readable strings for global UX toggles and policy settings.
- **Risks:** High behavioral impact strings (single/double click, middle-click paste) require precision; restart requirement messaging must remain clear.
- **Study notes:** Track terminology around “Tablet Mode” and “touch-optimized mode” across KCM and tooltip copy.

## `sources/desktop/plasma-desktop/po/uk/kcmkclock.po`
- **Purpose:** Ukrainian localization for Date & Time KCM (time, date, timezone, privilege/error messaging).
- **Important symbols/config:** `.ui` form labels (`dateandtime.ui`) plus backend failure messages from `main.cpp`; older translator metadata.
- **Dependencies:** Date/time KCM backend, privilege escalation path, timezone services.
- **Integration role:** Localized control surface and error reporting for system clock settings.
- **Risks:** `PO-Revision-Date` is much older than `POT-Creation-Date`, suggesting potential untranslated/new strings in full file.
- **Study notes:** Check admin/permission wording for clarity and consistency with current Polkit/system-settings behavior.

## `sources/desktop/plasma-desktop/po/uk/kcmmouse.po`
- **Purpose:** Localization for mouse/pointing-device KCM including extra button bindings and scrolling/acceleration behavior.
- **Important symbols/config:** Backend selection/load/save/disconnect errors; dedicated `ui/bindings.qml` flow for binding extra mouse buttons.
- **Dependencies:** Mouse KCM backend (Wayland path shown), QML UI, input device enumeration.
- **Integration role:** Localized configuration and diagnostics for pointer devices.
- **Risks:** Error strings still mention “сенсорними панелями” in some messages (touchpad wording bleed); potential copy inconsistency.
- **Study notes:** Audit shared error templates between mouse/touchpad modules to avoid cross-module terminology mistakes.

## `sources/desktop/plasma-desktop/po/uk/kcmqtquicksettings.po`
- **Purpose:** Localization for advanced Plasma QtQuick rendering settings.
- **Important symbols/config:** Warning banner about breakage risk; selectable scenegraph backends (`Automatic`, `Open GL`, `Software`, `Vulkan`), render loop options, force GL core profile.
- **Dependencies:** QtQuick/SceneGraph runtime behavior, Plasma config UI.
- **Integration role:** Exposes low-level rendering toggles to advanced users in localized form.
- **Risks:** Safety warning must stay unambiguous; mistranslation can encourage unsafe changes.
- **Study notes:** Preserve backend names exactly where they are technical identifiers.

## `sources/desktop/plasma-desktop/po/uk/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attach flow).
- **Important symbols/config:** Wizard page text from `.ui`, protocol-specific guidance strings in `knetattach.cpp`, connect/save button labels.
- **Dependencies:** KIO network protocols and wizard backend logic.
- **Integration role:** User-facing localization for creating persistent remote-folder entries.
- **Risks:** Very old revision date relative to POT may indicate lag; protocol help text may be semantically outdated.
- **Study notes:** Recheck terminology for protocol names and “Save & Connect” actions against current UI conventions.

## `sources/desktop/plasma-desktop/po/uk/org.kde.plasma.emojier.po`
- **Purpose:** Localization of Emoji Selector applet/app (search, history, skin tones, copy actions, categories).
- **Important symbols/config:** Rich QML contexts; dual tone/variant selection flow; copied-to-clipboard notification `%1`.
- **Dependencies:** Emoji data model (`emojicategory.cpp`), QML UI, clipboard integration.
- **Integration role:** Supplies full Ukrainian UX for emoji browsing and insertion workflows.
- **Risks:** Emoji skin-tone labels must remain culturally neutral and consistent; category names should match upstream taxonomy.
- **Study notes:** Confirm accessibility strings (`@info:whatsthis`, tooltips) remain concise and distinct from visible labels.

## `sources/desktop/plasma-desktop/po/uk/plasma-desktop-sddm-theme.po`
- **Purpose:** Localization for Plasma’s SDDM login theme (username/password/session/power actions).
- **Important symbols/config:** Login form placeholders, lock-state notice, suspend/restart/shutdown actions, virtual keyboard toggle.
- **Dependencies:** SDDM QML theme components (`Main.qml`, `Login.qml`, session/keyboard buttons).
- **Integration role:** Localized text shown pre-session on display manager screen.
- **Risks:** Security-critical UX (login failures, password prompts) requires exact wording; action ambiguity can be costly at login screen.
- **Study notes:** Validate capitalization/consistency between “Log in” action label variants and accessibility labels.

## `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for desktop folder containment applet (desktop icons, filtering, sorting, previews, context actions).
- **Important symbols/config:** Large config surface (`ConfigLocation`, `ConfigIcons`, `ConfigFilter`), plus folder model actions and notifications from C++ plugins.
- **Dependencies:** Plasma containment package QML + folder plugin backend (`foldermodel.cpp`, `viewpropertiesmenu.cpp`).
- **Integration role:** Core localized desktop-file-management behavior in Plasma desktop view.
- **Risks:** Large string volume + many modes increases consistency risk; broken placeholder/context can affect menus/notifications.
- **Study notes:** Pay attention to paired terms (arrangement/alignment/sort) across config dialog and context menu for terminological coherence.

## `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.panel.po`
- **Purpose:** Localization for panel editing overlay interactions.
- **Important symbols/config:** Widget context actions (`Remove`, `Configure…`, `Show Alternatives…`), spacer width/flexible size controls.
- **Dependencies:** Panel containment QML edit-mode overlay.
- **Integration role:** Localized panel customization UX during edit mode.
- **Risks:** Small but high-frequency UI; ambiguous terms here degrade discoverability quickly.
- **Study notes:** Keep consistency with similar actions in desktop containment and other widget context menus.

## `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Localization for keyboard layout applet configuration.
- **Important symbols/config:** Display style options, missing-flag placeholder, link to `kcm_keyboard` via “Configure…”.
- **Dependencies:** Keyboard layout applet QML + keyboard KCM integration.
- **Integration role:** Localized settings for how layout indicator appears in panel.
- **Risks:** Very compact catalog; UI changes can quickly produce untranslated additions.
- **Study notes:** Ensure short strings stay concise due to panel space constraints.

## `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.kicker.po`
- **Purpose:** Localization for Kicker app launcher (favorites, categories, search behavior, appearance).
- **Important symbols/config:** `code/tools.js` action strings, extensive `ConfigGeneral.qml` options, “New!” badges, search/no-match states.
- **Dependencies:** Launcher QML UI, activity/favorites/history systems, KRunner/search plugins.
- **Integration role:** Defines localized classic app-menu experience in Plasma panel.
- **Risks:** Similarity with Kickoff strings can drift terminology; behavior-option text must remain precise to avoid user confusion.
- **Study notes:** Compare equivalent options with Kickoff for consistency (favorites, search expansion, dark mode hint).

## `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.kickoff.po`
- **Purpose:** Localization for Kickoff launcher (sidebar, favorites/apps layouts, power/session buttons, search).
- **Important symbols/config:** Rich accessibility text (`@info:whatsthis`, tooltips), icon/label reset controls, grid/list mode options, action-button group behavior.
- **Dependencies:** Kickoff QML frontend, search plugins, user/session/power integration.
- **Integration role:** Main modern launcher localization in Plasma.
- **Risks:** High UX density and many toggles can introduce inconsistent phrasing; accessibility strings must track visible behavior changes.
- **Study notes:** Review parity with Kicker where feature overlap exists, while preserving Kickoff-specific wording.

## `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.kimpanel.po`
- **Purpose:** Localization for input method panel applet (IM list orientation, font, icon sizing, context actions).
- **Important symbols/config:** Appearance settings, custom font selection flow, runtime context menu actions (configure/reload/exit IM).
- **Dependencies:** Input method framework integration (IM service), panel applet QML.
- **Integration role:** Localized UI bridge between Plasma panel and IM engines.
- **Risks:** Terminology around “input method” and hide/show actions must be clear to avoid accidental IM shutdown.
- **Study notes:** Check that panel icon-size options map clearly to vertical/horizontal panel semantics.

## `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Localization for virtual desktop/activity pager applet.
- **Important symbols/config:** Config toggles for outlines/icons/wrap/navigation, layout mode, text display mode, context menu actions to manage desktops/activities.
- **Dependencies:** KWin virtual desktop/activity state, pager QML frontend.
- **Integration role:** Localized workspace-switching UI and related context actions.
- **Risks:** Activity vs virtual desktop terminology can be conflated; pluralized window-count tooltip strings must remain grammatically correct.
- **Study notes:** Validate translated distinctions between “activity” and “desktop” in all conditional strings.

## `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.showActivityManager.po`
- **Purpose:** Localization for small applet that opens Activity Manager and displays current activity info.
- **Important symbols/config:** Appearance options (current icon vs generic icon, current activity title), main tooltip/action text.
- **Dependencies:** Activity manager service and applet QML shell integration.
- **Integration role:** Lightweight entry point to activity management from panel/desktop.
- **Risks:** Minimal catalog but concept-heavy; must keep “current activity” wording exact.
- **Study notes:** Keep terminology synchronized with Pager and workspace settings references to activities.

## `sources/desktop/plasma-desktop/po/uk/plasma_applet_org.kde.plasma.showdesktop.po`
- **Purpose:** Localization for Show Desktop applet (minimize-all and peek modes).
- **Important symbols/config:** Distinct action/state labels (“Minimize All Windows” vs “Restore Windows”; “Peek” start/stop) and explanatory subtitles/tooltips.
- **Dependencies:** Window-management actions via KWin + applet controller QML.
- **Integration role:** Localized quick-control for revealing desktop without closing apps.
- **Risks:** State-toggle wording must be unambiguous to prevent accidental misuse.
- **Study notes:** Ensure “peek” semantics remain clearly different from full minimize behavior in translated copy.

