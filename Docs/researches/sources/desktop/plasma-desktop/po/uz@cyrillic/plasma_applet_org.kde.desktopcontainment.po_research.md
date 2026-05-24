# Research: sources/desktop/plasma-desktop/po/uz@cyrillic/plasma_applet_org.kde.desktopcontainment.po

Source group: `group-012381-1a425bfe678b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/kaccess.po`
- **Purpose:** Uzbek (Cyrillic) localization for the `kaccess` accessibility daemon/UI (AccessX gestures, modifier-key state notifications, activation/deactivation prompts).
- **Important symbols/config:** `msgctxt` for translator metadata and shortcut category naming; many `%1..%4` parameterized confirmation strings; `Plural-Forms: nplurals=1`.
- **Dependencies:** Text is consumed by `kaccess.cpp`/`main.cpp` via KDE i18n; tied to keyboard accessibility features (Sticky/Slow/Bounce/Mouse keys, screen reader toggle).
- **Integration role:** User-facing safety/confirmation layer for keyboard accessibility gesture triggers and state changes.
- **Risks:** Many empty `msgstr` and `#, fuzzy` entries in critical accessibility prompts; mixed terminology for modifiers (Ctrl/Control, AltGr/Alt Graph); very old translation revision vs new POT.
- **Study notes:** Verify placeholder ordering and quotes in multi-item activation/deactivation prompts; prioritize untranslated warning/confirmation text because it affects accidental feature toggles.

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/kcm_access.po`
- **Purpose:** Localization for Accessibility KCM (System Settings module) covering bell, keyboard filters, modifier keys, mouse navigation, zoom/magnifier, shake pointer, invert, colorblindness correction, screen reader.
- **Important symbols/config:** Numerous `.kcfg` labels map to real config keys (e.g., `StickyKeys`, `SlowKeysDelay`, `Enabled` for screen reader); rich QML contexts (`@label`, `@option:check`, accessibility text).
- **Dependencies:** `kcmaccess.cpp`, multiple QML pages, KWin effects, Orca integration (`gsettings`, `orca --setup` error text), notifications KCM linkage.
- **Integration role:** Primary translated UI for configuring accessibility behavior and effect plugins.
- **Risks:** Large untranslated surface (many empty strings) in modern QML UI; fuzzy old translations may mismatch updated wording; accessibility hints/tooltips missing in target locale.
- **Study notes:** Audit all KWin/Orca-related operational error messages first; ensure plural forms for `min/ms/px` remain correct under Uzbek plural rule (`nplurals=1`).

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/kcm_desktoppaths.po`
- **Purpose:** Localization for Desktop Paths KCM (Desktop/Documents/Downloads/etc. folder locations).
- **Important symbols/config:** QML labels and tooltips for XDG-like folder mappings; includes `UrlRequester` action text.
- **Dependencies:** `ui/main.qml`, `ui/UrlRequester.qml`; likely tied to path-setting backend for user directories.
- **Integration role:** Localized labels/explanations for default save/open folder routing across Plasma apps.
- **Risks:** Many key labels/tooltips still untranslated; legacy obsolete strings from older Konqueror-era module remain and can confuse maintenance.
- **Study notes:** Focus on current active `ui/main.qml` entries; obsolete block (`#~`) is historical and should not drive current QA priorities.

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/kcm_kded.po`
- **Purpose:** Localization for Background Services KCM (`kded6` service manager UI).
- **Important symbols/config:** Status/filter labels (“All Services”, “Running”, “Not Running”), start/stop action strings, restart/apply notices.
- **Dependencies:** `kcmkded.cpp` runtime error messages, `ui/main.qml`; interacts with KDE Service Manager (`kded6`).
- **Integration role:** Translated operator UI for enabling autoload and manually controlling service lifecycle.
- **Risks:** Error strings partly fuzzy/untranslated; one source message appears typo-like (“saved changed”), so translators may preserve awkward wording.
- **Study notes:** Validate action polarity text (“Enable/Disable automatically loading %1”) to avoid reversed meaning in Uzbek.

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/kcm_keyboard.po`
- **Purpose:** Localization for Keyboard KCM (layout management, switching behavior, repeat settings, model selection, preview app).
- **Important symbols/config:** Shortcut/action strings from `bindings.cpp`; many QML controls for layouts/switching; `%1` dynamic text for model/shortcut counts.
- **Dependencies:** `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `tastenbrett` preview app, multiple QML pages (`main.qml`, `Switching.qml`, etc.).
- **Integration role:** Critical translated UX for keyboard layout and XKB option workflows.
- **Risks:** Extensive untranslated modern UI strings; fuzzy carryover from old KDE3-era terminology; potential confusion between “layout”, “model”, “variant”, “spare layouts”.
- **Study notes:** High priority on shortcut and switching-policy labels because mistranslation can cause immediate misconfiguration.

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/kcm_smserver.po`
- **Purpose:** Localization for Session Management KCM (logout confirmation, restore policy, ignored apps, firmware/UEFI restart behavior).
- **Important symbols/config:** `.kcfg` entries (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`); QML messages include firmware restart outcomes.
- **Dependencies:** `smserversettings.kcfg`, `ui/main.qml`; runtime integration with session restore mechanism and firmware reboot request path.
- **Integration role:** Governs translated policy UI for startup/restore semantics and shutdown interaction safety.
- **Risks:** New firmware-related strings mostly untranslated; fuzzy legacy wording may not match current options (“default leave option” vs old shutdown terms).
- **Study notes:** Carefully verify ignored-apps help text examples (`xterm:org.kde.konsole.desktop`) to keep separators/instructions exact.

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/kcmkclock.po`
- **Purpose:** Localization for Date & Time KCM (NTP auto-sync, manual date/time, timezone).
- **Important symbols/config:** UI text from `dateandtime.ui`; backend failure strings (`Unable to change NTP settings`, set time/timezone failures).
- **Dependencies:** `dtime.cpp`, `main.cpp`, Qt UI form; likely privileged system time services.
- **Integration role:** User-visible translation for potentially privileged system clock operations.
- **Risks:** Critical failure messages are untranslated; old explanatory HTML text references legacy admin workflow and may be dated.
- **Study notes:** Prioritize translation of operational error strings first; they are key for diagnosing permission or service issues.

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/kcmmouse.po`
- **Purpose:** Localization for Mouse/Pointer KCM (device enablement, handedness, acceleration, scrolling, extra button bindings).
- **Important symbols/config:** Backend/runtime errors in `kcm.cpp` and Wayland backend; QML labels for speed/acceleration/scroll direction and binding wizard.
- **Dependencies:** `backends/kwin_wl/kwin_wl_backend.cpp`, `kcm.cpp`, `ui/main.qml`, `ui/bindings.qml`; backend-selection logic (X11/Wayland/device availability).
- **Integration role:** Frontend translation over per-device pointer settings and bindable extra buttons.
- **Risks:** Many diagnostic strings untranslated, reducing supportability; old obsolete block reflects very different legacy feature set (cursor themes, icon click behavior), increasing maintenance noise.
- **Study notes:** Keep terms consistent for “pointer speed” vs “pointer acceleration”; users often treat these as distinct controls.

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/knetattach.po`
- **Purpose:** Localization for Network Folder Wizard (`knetattach`) for WebDAV/SSH/FTP/SMB remote folder setup.
- **Important symbols/config:** Wizard instructions, connection types, parameter labels (`server`, `port`, `protocol`, `folder`, `encoding`), connect/save actions.
- **Dependencies:** `knetattach.cpp`, `knetattach.ui`, `main.cpp`; relies on KIO network protocols for actual mounting/access.
- **Integration role:** Guided entry point for creating reusable network folder links in desktop environment.
- **Risks:** Some core fields (`Protocol`, `Encoding`) are untranslated while nearby text is translated; inconsistent completion hurts usability.
- **Study notes:** Verify protocol-specific instruction text stays aligned with selected transport (WebDAV/SSH/FTP/SMB) and button behavior (“Save & Connect” vs “Connect”).

## FILE: `sources/desktop/plasma-desktop/po/uz@cyrillic/plasma_applet_org.kde.desktopcontainment.po`
- **Purpose:** Localization for Plasma desktop containment/folder view applet configuration and context menus.
- **Important symbols/config:** Config pages (`Location`, `Icons`, `Filter`), context actions (`Refresh`, `Move to Trash`, `Properties`), sorting/icon-size/view-mode labels, folder model notifications.
- **Dependencies:** QML under `package/contents/ui/*`, C++ plugin code (`plugins/folder/foldermodel.cpp`, `viewpropertiesmenu.cpp`, `directorypicker.cpp`).
- **Integration role:** Core translated UX for desktop icon view behavior, filtering, arrangement, previews, and file actions.
- **Risks:** Very broad untranslated modern surface in high-frequency desktop interactions; ambiguous terminology (“Show matching/Hide matching”, “Lock in place”) can mislead if partially translated.
- **Study notes:** Prioritize active context-menu/action strings first (daily-use impact), then config-page explanatory text; keep sorting/arrangement vocabulary consistent across QML and menu code.

