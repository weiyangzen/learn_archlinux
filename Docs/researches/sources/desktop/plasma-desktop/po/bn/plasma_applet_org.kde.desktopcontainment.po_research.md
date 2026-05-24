# Research: sources/desktop/plasma-desktop/po/bn/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-011954-a244cf3339c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/po/bn/kaccess.po`

- **Purpose**: Bengali localization for the `kaccess` runtime accessibility helper (AccessX notifications, toggle confirmations, and shortcut category labels).
- **Important symbols/config**:
  - Header metadata: very old `PO-Revision-Date` (2004) vs recent `POT-Creation-Date` (2026-05-09).
  - Strings map directly to `kaccess.cpp` and `main.cpp` UI/runtime messages.
  - Contains many state-transition messages for modifier/lock keys and AccessX features (`Slow keys`, `Bounce keys`, `Sticky keys`, `Mouse keys`).
- **Dependencies**:
  - KDE i18n pipeline (`kde-format`, `msgctxt`, plural handling).
  - Source-side behavior in `kaccess.cpp` for gesture-triggered confirmations/notifications.
- **Integration role**: Provides end-user text for accessibility feedback flows; missing translations fall back to source language.
- **Risks**:
  - Large number of empty `msgstr` entries means incomplete Bengali UX.
  - `#, fuzzy` entries may be outdated/semantically wrong.
  - Mixed legacy terminology (`Win/Meta/Super/Hyper`) may confuse if not consistently translated.
- **Study notes**:
  - Prioritize translating high-frequency runtime alerts and confirmation dialogs first.
  - Recheck plural forms and context-specific labels (`@title`, shortcut category names).

---

## `sources/desktop/plasma-desktop/po/bn/kcm_access.po`

- **Purpose**: Bengali localization for the Accessibility KCM (System Settings module), including QML UI, keyboard/mouse/screen reader options, and effect toggles.
- **Important symbols/config**:
  - Extensive coverage of `.kcfg` labels (`kcmaccessibility*.kcfg`) and QML pages (`ui/*.qml`).
  - Includes Orca integration error strings (`gsettings`, `orca --setup`).
  - Uses pluralized suffix units (`ms`, `min`, `px`) and many `msgctxt` UI semantics.
- **Dependencies**:
  - KDE KCM/QML stack, KWin effects (Invert, Zoom, Shake Pointer), Orca screen reader availability.
  - Config schema generated from `.kcfg` entries.
- **Integration role**: Localizes nearly all user-facing controls for accessibility settings and explanatory tooltips.
- **Risks**:
  - Significant untranslated surface (`msgstr ""`) in modern QML sections.
  - Old fuzzy carryovers from legacy UI text may mismatch new wording.
  - Accessibility text quality is high-impact; poor translation can reduce usability for target users.
- **Study notes**:
  - Validate terminology consistency across pages (e.g., “visual bell”, “sticky keys”, “screen reader”).
  - Prioritize tooltip/instruction strings that describe behavior, not just labels.

---

## `sources/desktop/plasma-desktop/po/bn/kcm_desktoppaths.po`

- **Purpose**: Bengali localization for Desktop Paths KCM (standard user folders like Desktop/Documents/Downloads/etc.).
- **Important symbols/config**:
  - Main strings from `ui/main.qml` and `ui/UrlRequester.qml`.
  - Focus on folder labels plus accessible tooltip descriptions.
- **Dependencies**:
  - XDG user directory concepts (desktop/documents/downloads/public/templates/projects).
  - QML form controls for path selection.
- **Integration role**: Supplies localized labels/help text for default folder path management.
- **Risks**:
  - Several core labels remain fuzzy or untranslated; may degrade discoverability.
  - Old obsolete block shows historical module scope drift (legacy Konqueror-related strings), increasing maintenance noise.
- **Study notes**:
  - Keep naming aligned with current Plasma vocabulary (“folder” vs “path”).
  - Verify Bengali phrasing for accessibility descriptions (screen-reader clarity).

---

## `sources/desktop/plasma-desktop/po/bn/kcm_kded.po`

- **Purpose**: Bengali localization for Background Services manager KCM (`kded6` service control UI/status).
- **Important symbols/config**:
  - Runtime error messages for start/stop failures and save-notify failures.
  - QML strings cover filters (`All/Running/Not Running`), startup toggles, and action buttons.
- **Dependencies**:
  - KDE daemon/service manager (`kded6`) availability and DBus/service control paths.
  - QML list/group UI for service categories.
- **Integration role**: Enables localized service-management workflow and warning/status messaging.
- **Risks**:
  - Fuzzy translations around operational errors can obscure actionable diagnostics.
  - Empty `msgstr` entries in newer warning/help text reduce user guidance when `kded6` is missing or restarts.
- **Study notes**:
  - Keep imperative actions (“Start”, “Stop”, “Enable on startup”) short and unambiguous.
  - Error strings with `%1` placeholders should preserve interpolation order/meaning.

---

## `sources/desktop/plasma-desktop/po/bn/kcm_keyboard.po`

- **Purpose**: Bengali localization for Keyboard KCM (layouts, switching behavior, repeat settings, model selection, shortcuts, preview).
- **Important symbols/config**:
  - Sources include `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett/main.cpp`, and many QML files.
  - Covers both desktop and phone QML variants (`main.qml`, `main_phone.qml`).
  - Includes dynamic placeholders/plurals (`%1`, `%1 ms`, `%1 repeats/s`, pluralized “shortcuts”).
- **Dependencies**:
  - XKB model/layout infrastructure; layout preview tool (`tastenbrett`); KDE shortcut framework.
  - Wayland/X11 behavioral differences called out in text (legacy shortcuts).
- **Integration role**: Localizes broad keyboard configuration surface, including advanced switching policy and option groups.
- **Risks**:
  - Very large legacy obsolete section can hide active-string gaps.
  - Fuzzy entries on critical navigation/actions (add/remove/switch/preview) can cause UX inconsistency.
  - Placeholder-heavy strings are error-prone if format tokens are altered.
- **Study notes**:
  - Audit active vs obsolete entries before translation effort.
  - Test translated UI for clipping in controls with short labels/buttons.

---

## `sources/desktop/plasma-desktop/po/bn/kcm_smserver.po`

- **Purpose**: Bengali localization for Session Management KCM (logout confirmation, session restore policy, ignored apps, firmware-restart options).
- **Important symbols/config**:
  - `.kcfg` keys: `confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`.
  - QML adds modern firmware/UEFI restart messaging and “Restart Now” action.
- **Dependencies**:
  - Plasma session restore system; app identifier parsing for ignore list.
  - Platform support for firmware setup reboot requests.
- **Integration role**: Provides localized text for session behavior policy and advanced reboot-to-firmware UX.
- **Risks**:
  - Legacy translation baseline (2004) vs modern firmware-related features likely untranslated.
  - Ambiguous terms around “session” can cause misconfiguration without precise translation.
- **Study notes**:
  - Keep distinction clear: restore-on-last-logout vs manually saved session vs empty session.
  - Preserve examples in ignore-list help text (`xterm:org.kde.konsole.desktop`) exactly.

---

## `sources/desktop/plasma-desktop/po/bn/kcmkclock.po`

- **Purpose**: Bengali localization for Date & Time KCM (time/date, timezone, NTP/system time setting errors).
- **Important symbols/config**:
  - UI strings from `dateandtime.ui` and backend errors from `main.cpp`.
  - Includes root/admin privilege explanatory text in `dtime.cpp`.
- **Dependencies**:
  - System time/NTP/timezone management backend and permissions model.
  - Qt widgets (`QCheckBox`, `KDatePicker`, timezone viewer tab).
- **Integration role**: Localizes both settings controls and failure feedback when system time operations cannot be applied.
- **Risks**:
  - Fuzzy/awkward Bengali in explanatory paragraphs may reduce clarity on privilege requirements.
  - Untranslated backend failure strings (“Unable to set timezone”, etc.) hurt troubleshooting.
- **Study notes**:
  - Prioritize concise, accurate error translations.
  - Ensure terminology differentiates date/time vs timezone vs NTP auto-sync.

---

## `sources/desktop/plasma-desktop/po/bn/plasma_applet_org.kde.desktopcontainment.po`

- **Purpose**: Bengali localization for Plasma desktop containment/folder view applet (desktop icons, sorting, filtering, previews, location modes, context menus).
- **Important symbols/config**:
  - QML config pages: `ConfigLocation`, `ConfigIcons`, `ConfigFilter`, overlay and dialogs.
  - C++ backend strings from folder plugin (`foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
  - Includes actions for trash, restore, refresh, target-link diagnostics, and desktop warnings.
- **Dependencies**:
  - Plasma containment + folder plugin model/view stack.
  - File operations integration (trash, open, properties, paste, sort/arrange state).
- **Integration role**: Localizes core desktop interaction layer and context menus users invoke frequently.
- **Risks**:
  - High-volume untranslated/fuzzy UI leads to mixed-language desktop context menus.
  - Action labels in file operations are safety-critical (`Move to Trash`, `Remove`, `Restore`) and must be unambiguous.
  - Obsolete legacy block is very large, increasing maintenance overhead and potential confusion during updates.
- **Study notes**:
  - Prioritize active context-menu verbs and warning notifications first.
  - Verify consistency between config-page terms and right-click menu terms (sort, arrangement, previews, lock).

