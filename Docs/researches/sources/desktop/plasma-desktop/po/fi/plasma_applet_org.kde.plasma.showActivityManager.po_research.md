# Research: sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.showActivityManager.po

Source group: `group-012052-1a167b2fb416`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-desktop/po/fi/kcm_touchpad.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/kcm_touchpad.po)
- **Purpose:** Finnish localization for the Touchpad KCM (backend errors + full QML settings UI text).
- **Important symbols/config:** References `kcm.cpp`, `backends/kwin_wayland`, `backends/x11`, and `ui/main.qml`; extensive use of `msgctxt` for accessibility/UI semantics.
- **Dependencies/integration:** Consumed by Plasma System Settings touchpad module across Wayland/X11 backends.
- **Risks/study notes:** Multiple `#, fuzzy` entries and some empty `msgstr` (e.g., backend-selection error, some scroll/tap option labels) indicate partial translation coverage.

### [sources/desktop/plasma-desktop/po/fi/kcm_touchscreen.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/kcm_touchscreen.po)
- **Purpose:** Finnish strings for Touchscreen KCM (device selection, enable toggle, target display mapping).
- **Important symbols/config:** `kcmtouchscreen.cpp` format string for model/geometry; UI labels in `ui/main.qml`.
- **Dependencies/integration:** Used by touchscreen settings page in Plasma System Settings.
- **Risks/study notes:** `PO-Revision-Date` (2024) lags `POT-Creation-Date` (2026), with fuzzy markers suggesting potential stale wording.

### [sources/desktop/plasma-desktop/po/fi/kcm_workspace.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/kcm_workspace.po)
- **Purpose:** Localization for Workspace behavior KCM (clicking, scrolling, drag/drop, tablet mode, Plasma tooltips/OSD).
- **Important symbols/config:** Maps to QML plus `workspaceoptions_*.kcfg` keys (`singleClick`, `smoothScroll`, `tabletMode`, `primarySelection`, OSD/tooltips toggles).
- **Dependencies/integration:** Bridges Plasma UI controls to KDE globals/KWin/Plasma settings backends.
- **Risks/study notes:** Contains fuzzy items and at least one empty translation (`Tablet Mode` virtual-keyboard tip), so some UI text may fall back to source language.

### [sources/desktop/plasma-desktop/po/fi/kcmkclock.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/kcmkclock.po)
- **Purpose:** Finnish localization for Date & Time KCM (NTP/timezone/system time operations).
- **Important symbols/config:** Strings from `dateandtime.ui`, `dtime.cpp`, and `main.cpp` error paths (`Unable to set current time/timezone/NTP`).
- **Dependencies/integration:** Used by privileged date/time control flow in System Settings.
- **Risks/study notes:** Revision is older than POT; large obsolete block suggests legacy churn and potential untranslated new additions in future updates.

### [sources/desktop/plasma-desktop/po/fi/kcmmouse.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/kcmmouse.po)
- **Purpose:** Localization for pointer-device (mouse/trackball) KCM including extra-button bindings and behavior controls.
- **Important symbols/config:** Backend errors (`kcm.cpp`, `kwin_wl_backend.cpp`), binding UI (`ui/bindings.qml`), general behavior (`ui/main.qml`).
- **Dependencies/integration:** Connected to KWin/Wayland device backend and System Settings KCM shell.
- **Risks/study notes:** Mixed fuzzy status and at least one empty current string (`Enable device`) indicate incomplete Finnish coverage.

### [sources/desktop/plasma-desktop/po/fi/kcmqtquicksettings.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/kcmqtquicksettings.po)
- **Purpose:** Translation for advanced QtQuick rendering settings KCM used by Plasma.
- **Important symbols/config:** `kcfg_SceneGraphBackend`, `kcfg_RenderLoop`, `kcfg_ForceGlCoreProfile`; options include Automatic/OpenGL/Software/Vulkan and Basic/Threaded.
- **Dependencies/integration:** Affects Plasma QtQuick runtime rendering path.
- **Risks/study notes:** High-impact settings (explicit warning in UI text); translation seems mostly complete and current.

### [sources/desktop/plasma-desktop/po/fi/knetattach.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/knetattach.po)
- **Purpose:** Localization for Network Folder Wizard (WebDAV/SSH/FTP/SMB attach flow).
- **Important symbols/config:** Wizard pages in `knetattach.ui`; protocol-specific instructions and connect/save actions in `knetattach.cpp`.
- **Dependencies/integration:** Integrates with KDE network location mounting/remote folder creation flow.
- **Risks/study notes:** Very old PO revision (2014) vs recent POT implies likely stale terminology and missing newer strings.

### [sources/desktop/plasma-desktop/po/fi/org.kde.plasma.emojier.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/org.kde.plasma.emojier.po)
- **Purpose:** Emoji selector applet localization (search, recents, categories, skin tone variants, copy actions).
- **Important symbols/config:** `CategoryPage.qml`, `Emojier.qml`, `emojicategory.cpp` category taxonomy.
- **Dependencies/integration:** Used by Plasma emoji picker UI and clipboard interaction.
- **Risks/study notes:** Several new strings have empty `msgstr` (skin tones/variant dialogs) plus fuzzy flags; visible mixed-language UI is likely.

### [sources/desktop/plasma-desktop/po/fi/plasma-desktop-sddm-theme.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma-desktop-sddm-theme.po)
- **Purpose:** Localization for Plasma SDDM login theme (auth fields, session/layout, power actions).
- **Important symbols/config:** QML files `Login.qml`, `Main.qml`, `KeyboardButton.qml`, `SessionButton.qml`.
- **Dependencies/integration:** Consumed at display-manager login screen.
- **Risks/study notes:** Mostly translated, but fuzzy markers indicate wording still under review for some accessibility/action labels.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.desktopcontainment.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.desktopcontainment.po)
- **Purpose:** Major localization for desktop containment/folder view configuration and context menus.
- **Important symbols/config:** `ConfigLocation.qml`, `ConfigIcons.qml`, `ConfigFilter.qml`, `foldermodel.cpp`, `viewpropertiesmenu.cpp`.
- **Dependencies/integration:** Core desktop icons/folder behavior in Plasma shell.
- **Risks/study notes:** Large and evolving surface; fuzzy tags and at least one empty string (`Typing on the desktop:`) suggest partial untranslated UX.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.panel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.panel.po)
- **Purpose:** Localization for panel edit overlay actions and spacer settings.
- **Important symbols/config:** `ConfigOverlay.qml`, `main.qml` accessibility/entrypoint labels.
- **Dependencies/integration:** Used in Plasma panel editing mode.
- **Risks/study notes:** Small file, mostly covered; fuzzy markers indicate minor label-polish pending.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.keyboardlayout.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.keyboardlayout.po)
- **Purpose:** Translation for keyboard layout applet configuration UI.
- **Important symbols/config:** `configGeneral.qml` controls display style (label/flag behavior), layout list, and link to keyboard KCM.
- **Dependencies/integration:** Works with keyboard layout switching applet + `kcm_keyboard`.
- **Risks/study notes:** Old revision date and fuzzy markers imply possible drift from current UI terminology.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.kicker.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.kicker.po)
- **Purpose:** Localization for Kicker application launcher (favorites, categories, search/options, badges).
- **Important symbols/config:** `code/tools.js`, `ConfigGeneral.qml`, `DashboardRepresentation.qml`, delegate files for badges/actions.
- **Dependencies/integration:** Plasma launcher alternative integrated with activities/recent data.
- **Risks/study notes:** Newer strings include empty translations (e.g., default icon reset, “New!” badge-related text), likely causing English fallbacks.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.kickoff.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.kickoff.po)
- **Purpose:** Localization for Kickoff launcher (sidebar, favorites/apps layout, power/session buttons, search UX).
- **Important symbols/config:** `ConfigGeneral.qml` extensive behavior knobs; `Footer.qml`, `Header.qml`, delegates, `LeaveButtons.qml`.
- **Dependencies/integration:** Primary Plasma app launcher; ties to search plugins, user settings, session actions.
- **Risks/study notes:** Broad coverage and mostly translated; fuzzy markers remain on some context-rich UI strings.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.kimpanel.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.kimpanel.po)
- **Purpose:** Localization for input method panel applet (appearance/orientation/font/actions).
- **Important symbols/config:** `ConfigAppearance.qml` for IM list orientation, custom font, panel icon sizing; `ContextMenu.qml` runtime controls.
- **Dependencies/integration:** Integrates with external input method frameworks and Plasma panel.
- **Risks/study notes:** Current and mostly complete; lower risk aside from normal fuzzy-review churn.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.pager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.pager.po)
- **Purpose:** Localization for virtual desktop/activity pager widget.
- **Important symbols/config:** `configGeneral.qml` options for outlines, layout mode, label mode, behavior on selecting current desktop/activity.
- **Dependencies/integration:** Depends on KWin virtual desktop/activity state and pager context menu actions.
- **Risks/study notes:** Mostly translated; some comments indicate nuanced wording ambiguity (desktop vs activity), worth terminology QA.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.showActivityManager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.showActivityManager.po)
- **Purpose:** Localization for activity manager trigger applet.
- **Important symbols/config:** `ConfigAppearance.qml` toggles current-activity icon/name; `main.qml` tooltip/action strings.
- **Dependencies/integration:** Integrates with Plasma Activities subsystem.
- **Risks/study notes:** Small, focused, mostly complete; minimal risk.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.showdesktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.showdesktop.po)
- **Purpose:** Localization for “Show Desktop” applet modes (minimize-all vs peek).
- **Important symbols/config:** `MinimizeAllController.qml` and `PeekController.qml` action/tooltip variants.
- **Dependencies/integration:** Hooks into window management state transitions.
- **Risks/study notes:** Compact and mostly complete; fuzzy flag on one accessibility label only.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.taskmanager.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.taskmanager.po)
- **Purpose:** Large localization surface for Task Manager (appearance, grouping, sorting, filters, context menu, media controls, tooltips).
- **Important symbols/config:** `ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`, plus backend recent-items actions.
- **Dependencies/integration:** Central panel widget; integrates with KWin, audio streams, activities/desktops, recent files/places, media sessions.
- **Risks/study notes:** High-change/high-impact file; fuzzy entries present and at least one likely semantic inconsistency (`Unmute %1` mapped to “Vaimenna %1”) merits targeted review.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.trash.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.trash.po)
- **Purpose:** Localization for Trash widget status text and actions.
- **Important symbols/config:** `main.qml` statuses (`Emptying`, item count pluralization, `Open`, `Empty`, settings entry).
- **Dependencies/integration:** Uses trash backend state from Plasma/KIO.
- **Risks/study notes:** Current and clean; low risk.

### [sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.windowlist.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_applet_org.kde.plasma.windowlist.po)
- **Purpose:** Localization for Window List widget configuration and empty state.
- **Important symbols/config:** `ConfigGeneral.qml` options for active-app label mode, hover-open delay, filtering and sort modes.
- **Dependencies/integration:** Integrates with window model (desktop/activity/screen/minimized filters).
- **Risks/study notes:** Several untranslated entries remain (notably sort label/options and `%1 ms` plural forms), so fallback language exposure is likely.

### [sources/desktop/plasma-desktop/po/fi/plasma_runner_keys.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_runner_keys.po)
- **Purpose:** Localization for KRunner “keys” runner (shortcut lookup by name/description).
- **Important symbols/config:** `keysrunner.cpp` usage-tip pattern `:q:` and result label format `%1 - %2`.
- **Dependencies/integration:** KRunner plugin interacting with shortcut metadata.
- **Risks/study notes:** Small and current; low translation risk.

### [sources/desktop/plasma-desktop/po/fi/plasma_runner_kwin.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_runner_kwin.po)
- **Purpose:** Localization for KRunner action opening KWin debug console.
- **Important symbols/config:** `kwin-runner.cpp` command label + explanatory text.
- **Dependencies/integration:** KRunner plugin bound to KWin debug tooling.
- **Risks/study notes:** Very old PO revision vs modern POT suggests potential stale metadata, though string surface is tiny.

### [sources/desktop/plasma-desktop/po/fi/plasma_runner_plasma-desktop.po](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/fi/plasma_runner_plasma-desktop.po)
- **Purpose:** Localization for KRunner keywords/actions opening Plasma and KWin interactive consoles with optional script path (`:q:`).
- **Important symbols/config:** Keyword triggers (`desktop console`, `wm console`) and action descriptions in `plasma-desktop-runner.cpp`.
- **Dependencies/integration:** KRunner + Plasma desktop scripting console + KWin console.
- **Risks/study notes:** Very old revision (2012); English keywords are intentionally preserved for command triggers, but surrounding descriptions may need modern terminology review.

