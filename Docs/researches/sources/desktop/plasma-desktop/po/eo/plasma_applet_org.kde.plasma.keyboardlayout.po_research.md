# Research: sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.keyboardlayout.po

Source group: `group-012019-58cd197b1173`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/eo/kaccess.po`
- **Purpose:** Esperanto catalog for the `kaccess` accessibility daemon/UI messages (AccessX toggles, modifier key states, confirmation dialogs).
- **Important symbols/config:** Heavy use of `%1..%4` placeholders in activation/deactivation prompts; key-name constants (`AltGraph`, `Hyper`, `Super`, `Meta`); accessibility feature labels (`Slow/Bounce/Sticky/Mouse keys`).
- **Dependencies/integration:** Bound to `kaccess.cpp`/`main.cpp` runtime notifications and dialogs in Plasma accessibility flow.
- **Risks:** One visible malformed translation around quoted placeholders (`"%2", "%3 kaj "%4"`), plus older translator metadata vs newer POT date; potential grammar inconsistencies for state toggles.
- **Study notes:** Verify placeholder ordering and quote balance first; then audit consistency of “active/inactive/locked” terminology.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_access.po`
- **Purpose:** Esperanto strings for Accessibility KCM (QML pages + `.kcfg` options + KWin effect toggles + Orca integration errors).
- **Important symbols/config:** Many new context-tagged UI labels (`@option`, `@title`, `@info`), settings keys for bell/filters/mouse/zoom/screen reader.
- **Dependencies/integration:** Integrates with KWin effects (invert/zoom/shake), Orca (`gsettings`, `orca --setup`), and Notifications KCM.
- **Risks:** Large untranslated surface (many empty `msgstr`), many `fuzzy` entries, and pluralized unit labels (`min`, `ms`, `px`) that must stay consistent.
- **Study notes:** Prioritize untranslated user-facing controls/tooltips and all accessibility-critical explanatory text.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_activities.po`
- **Purpose:** Localization for Activities KCM editor/list/delete flows.
- **Important symbols/config:** Activity creation/edit/delete window titles, `%1` activity-name substitutions, per-activity behavior permissions.
- **Dependencies/integration:** QML UI for activity manager settings and lifecycle dialogs.
- **Risks:** Core label `"Activity Manager"` untranslated; several `fuzzy` modern-context strings.
- **Study notes:** Validate wording around destructive actions (“Delete Activity”) and `%1` interpolation.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_baloofile.po`
- **Purpose:** Esperanto UI for Baloo file indexing KCM.
- **Important symbols/config:** Indexing mode radios (none/names/names+content), pause/resume/delete index actions, location include/exclude controls, progress/status strings.
- **Dependencies/integration:** Baloo indexer state + KRunner/launcher search behavior messaging.
- **Risks:** Untranslated “Nothing (disable indexing entirely)”; multiple `fuzzy` strings in critical warning/info flows.
- **Study notes:** Check irreversible-action messaging clarity (delete index data) and `%1` size placeholder usage.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_desktoppaths.po`
- **Purpose:** Localization for user directory path KCM (desktop/documents/downloads/etc.).
- **Important symbols/config:** Standard XDG-like folder labels plus newer “Projects folder”.
- **Dependencies/integration:** QML path selectors and URL requester action text.
- **Risks:** New “Projects” strings marked `fuzzy`; wording reuse from other folders may be semantically off.
- **Study notes:** Ensure consistent folder naming style across all path fields.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_device_automounter.po`
- **Purpose:** Strings for removable-device automount policy KCM.
- **Important symbols/config:** Per-device columns (“On Login”, “On Attach”), remembered/unknown device policy text, UDI display.
- **Dependencies/integration:** `DeviceModel.cpp` + UI file text for automount behavior.
- **Risks:** Some older/awkward translations and at least one `fuzzy` long explanation; typo-like grammar in legacy lines.
- **Study notes:** Re-check policy descriptions for precision (unknown vs remembered devices) because behavior is security/usability-sensitive.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_gamecontroller.po`
- **Purpose:** Localization for Game Controller KCM diagnostics/mapping display.
- **Important symbols/config:** Device type/controller type/connection type enums; button labels (“A button”, “Guide button”, etc.); axis state labels.
- **Dependencies/integration:** `device.cpp`, models, QML tester/details panel.
- **Risks:** Many untranslated enum/button strings and several `fuzzy` replacements.
- **Study notes:** Complete hardware taxonomy first (type/connection/button names), then UI hints/tooltips.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_kded.po`
- **Purpose:** Strings for background services manager KCM (`kded6`) start/stop/autoload controls.
- **Important symbols/config:** Service state labels, filter list values, restart/apply status notices.
- **Dependencies/integration:** `kcmkded.cpp` error paths + QML service list/actions.
- **Risks:** Minor grammar issue in error text (“saved changed” source-side), several `fuzzy` modern-context labels.
- **Study notes:** Keep “running/not running/startup/load-on-demand” terminology strictly consistent.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_keyboard.po`
- **Purpose:** Esperanto localization for keyboard model/layout/repeat/switching KCM and preview tool.
- **Important symbols/config:** Layout switching shortcuts, `NumLock on startup`, spare layouts, switching scope behavior, test area labels.
- **Dependencies/integration:** `bindings.cpp`, `keyboardmodel.cpp`, `tastenbrett` preview app, multi-page QML.
- **Risks:** Some new strings untranslated (`Reset`, explanatory infos), multiple `fuzzy` annotations in phone UI/new contexts.
- **Study notes:** Audit all shortcut-related strings for consistency with global shortcut UI wording.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_keys.po`
- **Purpose:** Global shortcuts KCM localization (applications/commands/services/common actions, import/export schemes).
- **Important symbols/config:** Conflict-resolution dialogs with rich placeholders, shortcut editing states, export/import dialogs.
- **Dependencies/integration:** `globalaccel` daemon interaction and QML management UI.
- **Risks:** Translator name/email placeholders empty; many `fuzzy` accessibility/context updates.
- **Study notes:** Verify all conflict dialogs keep `%1..%5` semantic order; high-impact for user trust.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_krunnersettings.po`
- **Purpose:** KRunner settings page localization.
- **Important symbols/config:** Position (top/center), history mode radios, clear-history scope by activity, plugin configuration button.
- **Dependencies/integration:** KRunner history storage and activity-aware clearing.
- **Risks:** Several `fuzzy` modern context-label updates.
- **Study notes:** Confirm distinction between “suggestions” vs “auto-complete” remains clear.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_landingpage.po`
- **Purpose:** Landing-page KCM strings for quick appearance/behavior controls.
- **Important symbols/config:** `.kcfg` keys (color scheme, single-click, automatic look-and-feel switching, animation factor), quick theme switch labels.
- **Dependencies/integration:** KDE globals + look-and-feel package selection.
- **Risks:** Several key new strings untranslated (automatic/day-night theme usage, global theme button labels).
- **Study notes:** Treat this as first-run UX text; prioritize clarity and brevity.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_plasmasearch.po`
- **Purpose:** Localization for Plasma Search plugin management and plugin installer flows.
- **Important symbols/config:** Favorite/available plugins lists, install/uninstall confirmations, script/packagekit risk dialogs.
- **Dependencies/integration:** KRunner/App Launcher/Overview plugin stack + installer jobs (`PackageKit`, scripts, zypper RPM job).
- **Risks:** Security-sensitive warnings must be precise; some toolbar strings marked `fuzzy`.
- **Study notes:** Validate risk/confirmation wording before cosmetic strings.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_recentFiles.po`
- **Purpose:** Activity history/recent-files retention KCM localization.
- **Important symbols/config:** retention duration units/plurals, clear-history scopes, remember/deny app lists.
- **Dependencies/integration:** `kactivitymanagerd` plugin settings and UI form.
- **Risks:** Small formatting issue in `"For "` token spacing; otherwise mostly complete.
- **Study notes:** Re-check pluralization outputs and policy labels (`allowed` vs `blocked`) for ambiguity.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_smserver.po`
- **Purpose:** Session management KCM strings (logout confirmation, restore mode, firmware reboot target).
- **Important symbols/config:** Radios for session restore mode, ignored app identifiers, UEFI/firmware entry options, restart-now flow.
- **Dependencies/integration:** Session manager + firmware-reboot capability path.
- **Risks:** Several `fuzzy` conversions around firmware wording; ensure consistency between “UEFI settings” and “firmware setup screen”.
- **Study notes:** Keep help text for ignore-list syntax exact (desktop IDs vs executables).

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (predicate-driven automations).
- **Important symbols/config:** Predicate types (property match/conjunction/disjunction/interface match), command expansions (`%f`, `%d`, `%i`), validation errors.
- **Dependencies/integration:** Qt UI forms + Solid device interface classes + desktop file generator.
- **Risks:** Legacy wording/typos in translations (“nevalida”, “etsas”); technical placeholder docs must remain exact.
- **Study notes:** Preserve command-expansion tokens verbatim; these are operational, not just descriptive.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_splashscreen.po`
- **Purpose:** Splash screen selection KCM localization.
- **Important symbols/config:** “None” mode, preview/remove actions, delete restrictions for active/system themes.
- **Dependencies/integration:** Splash theme manager + QML list/actions.
- **Risks:** Several `fuzzy` tooltip/action texts.
- **Study notes:** Ensure delete restriction messages are distinct (active vs system-installed).

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_tablet.po`
- **Purpose:** Drawing tablet KCM localization (display mapping, stylus/pad bindings, calibration, tester).
- **Important symbols/config:** action modes (keyboard/mouse/pen/scroll/disabled), orientation/map modes, calibration workflow text, event log labels.
- **Dependencies/integration:** Tablet input stack + per-device capabilities + QML tabs.
- **Risks:** Many untranslated new strings (dial/ring, mouse-mode sync, calibration reset text), several `fuzzy` context shifts.
- **Study notes:** High complexity file; audit by tab (`Display`, `Pen`, `Pad`, `Tester`) to avoid partial terminology drift.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_touchpad.po`
- **Purpose:** Touchpad KCM localization for backend errors and gesture/click/scroll behavior.
- **Important symbols/config:** backend diagnostics (X11/Wayland), pointer acceleration, scrolling mode, tap/drag, multi-finger click mapping.
- **Dependencies/integration:** backend modules (`kwin_wayland`, `xlib`) + QML options.
- **Risks:** Mixed historic terminology (`touchpad` vs generic `pointer device`), some `fuzzy` updated labels.
- **Study notes:** Verify consistency with `kcmmouse` wording where settings overlap.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_touchscreen.po`
- **Purpose:** Touchscreen KCM localization (device enable + target display mapping).
- **Important symbols/config:** automatic display mapping option, device selector, enabled toggle.
- **Dependencies/integration:** touchscreen mapper and display inventory.
- **Risks:** Small file with a few `fuzzy` context annotations.
- **Study notes:** Ensure concise terminology parallels tablet/touchpad modules.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcm_workspace.po`
- **Purpose:** Workspace behavior KCM localization (tooltips/OSD, scrolling, click behavior, drag-drop, tablet mode).
- **Important symbols/config:** `.kcfg` keys for smooth scroll, single-click, DnD behavior, middle-click paste, tablet mode policy.
- **Dependencies/integration:** Plasma shell UI behavior + KWin input settings.
- **Risks:** Some `fuzzy` context changes; touch-mode renamed to tablet-mode in newer UX language.
- **Study notes:** Keep cross-module consistency with Landing Page and Folder View click semantics.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcmkclock.po`
- **Purpose:** Date/Time KCM localization (legacy QtWidgets UI).
- **Important symbols/config:** auto date/time, timezone tab, privilege/help messages, NTP/set-time/set-timezone failures.
- **Dependencies/integration:** system time services and privileged actions.
- **Risks:** Mostly old strings; POT is newer than revision date, so likely missing newer entries outside shown chunk.
- **Study notes:** Security/admin wording should remain formal and unambiguous.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcmmouse.po`
- **Purpose:** Mouse KCM localization (device, speed/acceleration, scroll behavior, extra button bindings).
- **Important symbols/config:** extra button binding workflow, middle-button emulation, invert scroll, “press middle and move to scroll”.
- **Dependencies/integration:** pointer backend + QML + binding subdialog.
- **Risks:** Some `fuzzy` context migrations; overlap with touchpad settings can cause term divergence.
- **Study notes:** Reconcile “pointer speed/scroll speed” phrasing with touchpad KCM for consistency.

## FILE: `sources/desktop/plasma-desktop/po/eo/kcmqtquicksettings.po`
- **Purpose:** Advanced QtQuick rendering backend settings KCM localization.
- **Important symbols/config:** scene graph backend (`Automatic/OpenGL/Software/Vulkan`), render loop (`Basic/Threaded`), force GL core profile.
- **Dependencies/integration:** Plasma QtQuick runtime rendering behavior.
- **Risks:** Warning text is critical; mistranslation could encourage unsafe toggling.
- **Study notes:** Keep technical terms untranslated where appropriate (`OpenGL`, `Vulkan`, `Render Loop`).

## FILE: `sources/desktop/plasma-desktop/po/eo/knetattach.po`
- **Purpose:** Network folder wizard localization (WebDAV/SSH/FTP/SMB attachment).
- **Important symbols/config:** protocol-specific guidance text, save/connect actions, folder parameters (server/port/user/path/encryption).
- **Dependencies/integration:** KDE network location/bookmark/mount workflow.
- **Risks:** Legacy UI wording and a typo in “Adoni retan dosierujon”.
- **Study notes:** Review step-by-step instructional tone for clarity to non-expert users.

## FILE: `sources/desktop/plasma-desktop/po/eo/org.kde.plasma.emojier.po`
- **Purpose:** Emoji picker app localization.
- **Important symbols/config:** category names, skin tone menu, recent/all pages, copy actions/feedback notifications.
- **Dependencies/integration:** clipboard operations + emoji metadata categories.
- **Risks:** Many untranslated modern strings (skin tone variants, placeholders, no-match states), several `fuzzy` updates.
- **Study notes:** Prioritize search/empty-state and skin-tone menu completeness.

## FILE: `sources/desktop/plasma-desktop/po/eo/plasma-desktop-sddm-theme.po`
- **Purpose:** SDDM login theme localization for Plasma desktop theme.
- **Important symbols/config:** username/password placeholders, session/keyboard layout menu labels, power actions, login-failed status.
- **Dependencies/integration:** SDDM greeter QML.
- **Risks:** Security/login UX text has many `fuzzy` entries and some untranslated strings (`Hibernate`).
- **Study notes:** Validate accessibility labels (`@action:button`, status messages) due to login criticality.

## FILE: `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Desktop containment/folder view applet localization (config pages + runtime context menus).
- **Important symbols/config:** icon arrangement/sort/alignment, previews, filtering, desktop typing behavior, location sources.
- **Dependencies/integration:** folder model/view, preview plugin dialog, containment config overlay.
- **Risks:** Very large surface with many `fuzzy` modern context tags; potential inconsistency between config UI and context menus.
- **Study notes:** Audit shared terms (`Sort`, `Arrange`, `Alignment`, `Locked`) across QML and C++ menu entries.

## FILE: `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.panel.po`
- **Purpose:** Panel applet/config overlay localization.
- **Important symbols/config:** widget actions (`Remove`, `Configure`, `Show Alternatives`), spacer width/flexibility, panel edit affordances.
- **Dependencies/integration:** panel editing mode and widget management overlay.
- **Risks:** Mostly `fuzzy` context refinements; low volume but high visibility.
- **Study notes:** Keep action verbs aligned with global Plasma widget menus.

## FILE: `sources/desktop/plasma-desktop/po/eo/plasma_applet_org.kde.plasma.keyboardlayout.po`
- **Purpose:** Keyboard layout indicator applet localization.
- **Important symbols/config:** display style choice (flag/code), “No flag available”, entry point to keyboard KCM.
- **Dependencies/integration:** keyboard layout applet + `kcm_keyboard`.
- **Risks:** Small file but includes `fuzzy` context updates.
- **Study notes:** Ensure compact phrasing (panel-constrained UI) and consistent “layout(s)” terminology.



