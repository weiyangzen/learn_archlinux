# Research: sources/desktop/plasma-desktop/po/kn/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012140-29bdaf5fd70d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/kn/kaccess.po`
- **Purpose:** Kannada localization for `kaccess` (keyboard accessibility daemon/tool), especially AccessX state changes, confirmations, and notifications.
- **Important symbols/config:** Dense `kaccess.cpp` message coverage for modifier-lock states, feature toggles (`Slow/Bounce/Sticky/Mouse keys`), and confirmation dialog text with `%1..%4` placeholders; plural rule `n != 1`.
- **Dependencies:** Bound to runtime strings in `kaccess.cpp`/`main.cpp`; uses KDE i18n context markers (`msgctxt`, `kde-format`).
- **Integration role:** User-facing text layer for accessibility gesture workflows and status reporting in Plasma.
- **Risks:** Very old PO revision date (2009) vs POT 2026; some untranslated/fuzzy entries (`Accessibility`, `Toggle Screen Reader On and Off`) may cause mixed-language UI.
- **Study notes:** Validate placeholder ordering in multi-feature activate/deactivate prompts and audit all `#, fuzzy`/empty `msgstr` entries first.

## FILE: `sources/desktop/plasma-desktop/po/kn/kcm_access.po`
- **Purpose:** Kannada localization for Accessibility KCM (System Settings module) spanning keyboard, bell, mouse keys, zoom/magnifier, screen reader, invert, shake pointer, and colorblindness correction.
- **Important symbols/config:** Many `.kcfg`-driven labels and modern QML UI strings (`ui/*.qml`); extensive use of accessibility-oriented context tags (`@label`, `@option:check`, `@info:tooltip`).
- **Dependencies:** `kcmaccess.cpp`, multiple `kcmaccessibility*.kcfg`, QML pages, and integrations with KWin effects + Orca (`gsettings`, `orca --setup` messages).
- **Integration role:** Translation surface for most modern Plasma accessibility settings UI.
- **Risks:** High untranslated volume (`msgstr ""`) and fuzzy legacy carryover; likely significant English fallback in Kannada UI.
- **Study notes:** Prioritize untranslated operational/error strings (Orca launch/gsettings failures) and verify units/plurals (`ms`, `min`) for correctness.

## FILE: `sources/desktop/plasma-desktop/po/kn/kcm_desktoppaths.po`
- **Purpose:** Kannada localization for Desktop Paths KCM (user folders: Desktop, Documents, Downloads, etc.).
- **Important symbols/config:** QML labels/tooltips in `ui/main.qml` and button text in `ui/UrlRequester.qml`; many strings are descriptive defaults for XDG-like folders.
- **Dependencies:** Path-management UI in Plasma settings; KDE i18n context for accessibility/tooltips.
- **Integration role:** Governs localized wording for folder location configuration.
- **Risks:** Multiple fuzzy translations and some untranslated strings; old translator metadata (2008) vs POT 2026 may miss newer folder types (Projects/Public/Templates wording).
- **Study notes:** Check consistency of “folder/path” terminology across all entries and update fuzzy items first.

## FILE: `sources/desktop/plasma-desktop/po/kn/kcm_device_automounter.po`
- **Purpose:** Kannada localization for removable-device automount KCM.
- **Important symbols/config:** UI text from `DeviceAutomounterKCM.ui`; model labels/status from `DeviceModel.cpp` (columns like `On Login`, `On Attach`, category buckets, UDI descriptions).
- **Dependencies:** Device model/backend and KCM UI; policy options for remembered vs unknown devices.
- **Integration role:** Explains automount policy and per-device override behavior to users.
- **Risks:** Fuzzy translations in explanatory `whatsThis`; policy semantics are subtle and mistranslation can invert behavior.
- **Study notes:** Re-verify negation-heavy options (unknown/remembered devices) and keep terminology aligned with current UI wording (“system” vs old “KDE”).

## FILE: `sources/desktop/plasma-desktop/po/kn/kcm_kded.po`
- **Purpose:** Kannada localization for background services manager KCM (`kded6` services control).
- **Important symbols/config:** Start/stop failure messages (`kcmkded.cpp`) and QML inline status/help text (`ui/main.qml`) for service state/filtering/actions.
- **Dependencies:** KDED service management backend and modern QML frontend.
- **Integration role:** User-facing diagnostics and controls for startup/load-on-demand services.
- **Risks:** Key failure string typo in source text (`saved changed`) is inherited; several fuzzy legacy entries remain.
- **Study notes:** Focus review on error-path strings and service action verbs (`Start/Stop`) for clarity and consistency.

## FILE: `sources/desktop/plasma-desktop/po/kn/kcm_keyboard.po`
- **Purpose:** Kannada localization for Keyboard KCM: layout switching, model selection, repeat settings, shortcuts, and switching policy.
- **Important symbols/config:** Strings across `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, plus rich QML (`main.qml`, `Switching.qml`, dialogs); includes placeholders and pluralized shortcut counts.
- **Dependencies:** XKB options/model metadata, keybinding UI, and layout preview app (`tastenbrett`).
- **Integration role:** Core localization for multilingual keyboard configuration experience.
- **Risks:** Many untranslated/fuzzy modern entries; semantic mistakes in shortcut/scope options can confuse users (window/app/desktop/global behavior).
- **Study notes:** Validate all accessibility labels and policy options first; then check old-vs-new terminology drift (`layouts`, `indicator`, `legacy shortcuts`).

## FILE: `sources/desktop/plasma-desktop/po/kn/kcm_smserver.po`
- **Purpose:** Kannada localization for Session Management KCM (logout confirmation, restore mode, ignored apps, firmware restart options).
- **Important symbols/config:** `smserversettings.kcfg` labels and QML UI messages (`ui/main.qml`) including firmware/UEFI status feedback.
- **Dependencies:** Session manager settings backend and firmware restart capability hooks.
- **Integration role:** Localized control of login/session restore behavior and leave/restart prompts.
- **Risks:** Fuzzy updates around changed wording (“Default leave option”, modern restore modes) may cause ambiguous behavior descriptions.
- **Study notes:** Carefully review explanatory text around ignored apps and firmware options; these are high-impact settings.

## FILE: `sources/desktop/plasma-desktop/po/kn/kcmkclock.po`
- **Purpose:** Kannada localization for Date & Time KCM.
- **Important symbols/config:** UI strings from `dateandtime.ui`, explanatory text from `dtime.cpp`, error messages in `main.cpp` for NTP/timezone/time setting failures.
- **Dependencies:** Time backend (including NTP integration) and privilege-sensitive settings operations.
- **Integration role:** Localized date/time/timezone configuration and failure reporting.
- **Risks:** Critical operational errors (`Unable to set current time/timezone`) currently untranslated; can degrade usability during failures.
- **Study notes:** Prioritize translation of error and permission-related messages; ensure “time zone” terminology is consistent.

## FILE: `sources/desktop/plasma-desktop/po/kn/kcmmouse.po`
- **Purpose:** Kannada localization for Mouse/Pointer KCM.
- **Important symbols/config:** Backend error messages (`kcm.cpp`, Wayland backend file), plus QML controls for device enablement, button mapping, acceleration, scrolling, and extra button bindings.
- **Dependencies:** Backend selection layer (Wayland/X11/device stack), dynamic device hotplug handling, QML UI.
- **Integration role:** User-facing localization for per-device pointer behavior and keybinding of extra buttons.
- **Risks:** Many new operational/error strings untranslated; these are shown during backend/device failures and are high importance.
- **Study notes:** Audit all backend failure messages first, then ensure input terminology (pointer speed vs acceleration vs scroll speed) stays distinct.

## FILE: `sources/desktop/plasma-desktop/po/kn/knetattach.po`
- **Purpose:** Kannada localization for Network Folder Wizard (`knetattach`) to create remote location entries (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Wizard instructional text in `knetattach.cpp` and form labels in `knetattach.ui`; protocol-specific guidance and save/connect actions.
- **Dependencies:** KDE network I/O paths and wizard UI.
- **Integration role:** Localized onboarding flow for attaching remote folders.
- **Risks:** Older terminology and translation quality issues in instructional lines could affect setup success; some newer labels (`Protocol`, `Encoding`) untranslated.
- **Study notes:** Recheck protocol names and action labels for modern consistency; ensure connection failure text is clear and actionable.

## FILE: `sources/desktop/plasma-desktop/po/kn/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Kannada localization for desktop containment/folder view applet (desktop icons, sorting, filtering, location, previews, overlay actions).
- **Important symbols/config:** Very broad QML/UI + C++ coverage (`Config*.qml`, `FolderView*.qml`, `foldermodel.cpp`, `viewpropertiesmenu.cpp`) with many menu/action/status strings.
- **Dependencies:** Folder model, trash actions, preview plugins, desktop toolbox integration.
- **Integration role:** Central translation layer for desktop icon view behavior and context menus.
- **Risks:** Large surface with many fuzzy/untranslated modern strings; inconsistencies here are highly visible in daily desktop workflows.
- **Study notes:** Prioritize action/menu labels and destructive actions (`Empty Trash`, `Remove`, `Move to Trash`) for clarity; then address advanced config labels.

## FILE: `sources/desktop/plasma-desktop/po/kn/plasma_applet_org.kde.plasma.pager.po`
- **Purpose:** Kannada localization for Pager applet (virtual desktops/activities overview and switching).
- **Important symbols/config:** Config QML (`configGeneral.qml`) for layout, text display, navigation wrapping, current-desktop selection behavior; runtime tooltip/context-menu text in `main.qml`.
- **Dependencies:** Virtual desktop/activity subsystems and pager widget UI.
- **Integration role:** Localized workspace navigation controls and status hints.
- **Risks:** Some strings still fuzzy; desktop/activity distinction must be translated precisely to avoid conceptual confusion.
- **Study notes:** Validate paired options where text changes by mode (activity vs virtual desktop) and plural tooltip strings.

## FILE: `sources/desktop/plasma-desktop/po/kn/plasma_applet_org.kde.plasma.taskmanager.po`
- **Purpose:** Kannada localization for Task Manager applet (appearance, grouping, sorting, context menus, media controls, tooltips).
- **Important symbols/config:** Extensive QML + backend strings (`backend.cpp`, `ConfigAppearance.qml`, `ConfigBehavior.qml`, `ContextMenu.qml`, `Task.qml`, `ToolTipInstance.qml`), many contextual labels and action variants.
- **Dependencies:** Window/task model, activities/desktops, audio stream controls, recent files/places integration.
- **Integration role:** Major user-facing localization for panel task interactions and window management actions.
- **Risks:** Large count of untranslated strings; semantic density is high (grouping/sorting/filtering policies), so mistranslation can change user expectations.
- **Study notes:** Prioritize context-menu window actions and behavior settings; then translate tooltip/accessibility strings and recent-items actions.

## FILE: `sources/desktop/plasma-desktop/po/kn/plasma_applet_org.kde.plasma.trash.po`
- **Purpose:** Kannada localization for Trash widget.
- **Important symbols/config:** Status states (`Emptying…`, item count plural, empty), menu actions (`Open`, `Empty`, settings) in `main.qml`.
- **Dependencies:** Trash backend status and standard Plasma applet menu.
- **Integration role:** Small but high-frequency widget localization.
- **Risks:** Some modern contexts added while older variants remain obsolete; ensure action/state distinction (“Empty” verb vs status) is preserved.
- **Study notes:** Validate plural forms and make sure destructive action wording is unambiguous.

## FILE: `sources/desktop/plasma-desktop/po/kn/plasma_applet_org.kde.plasma.windowlist.po`
- **Purpose:** Kannada localization for Window List applet.
- **Important symbols/config:** Config UI for scope filters, hover-open delay, sorting mode, active-app display (`ConfigGeneral.qml`), plus empty-state and desktop title strings in `main.qml`.
- **Dependencies:** Window model, virtual desktop/activity filtering, panel orientation behavior.
- **Integration role:** Localized alternative to task manager for listing/switching windows.
- **Risks:** Most new strings are untranslated; feature discoverability suffers (especially filtering/sorting settings).
- **Study notes:** Translate setting labels with sentence-completion style carefully to keep UI grammar natural.

## FILE: `sources/desktop/plasma-desktop/po/kn/plasma_runner_plasma-desktop.po`
- **Purpose:** Kannada localization for KRunner plugin commands that open Plasma/KWin interactive consoles.
- **Important symbols/config:** Runner keywords (`desktop console`, `wm console`, `... :q:`) and action descriptions in `plasma-desktop-runner.cpp`.
- **Dependencies:** KRunner command matching and console launch handlers.
- **Integration role:** Exposes localized descriptions for power-user command entry points.
- **Risks:** Keyword strings are functional triggers; translating them may affect discoverability expectations if users rely on English commands.
- **Study notes:** Treat keyword `msgid` semantics carefully (some are intended command tokens), and verify whether localization policy expects them translated or preserved.

