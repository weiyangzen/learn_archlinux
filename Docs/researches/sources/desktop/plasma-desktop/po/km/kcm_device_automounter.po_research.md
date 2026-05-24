# Research: sources/desktop/plasma-desktop/po/km/kcm_device_automounter.po

Source group: `group-012138-366e75dc2160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/km/kaccess.po`
- **Purpose:** Khmer localization for `kaccess` (keyboard accessibility daemon/tool): sticky/slow/bounce/mouse keys state changes, modifier lock notifications, and activation-confirmation dialogs.
- **Important symbols/config:** Extensive `%1..%4` placeholder dialogs; `msgctxt` for shortcut category naming; plural form is `nplurals=1`; many lock-key status strings map directly to `kaccess.cpp` line refs.
- **Dependencies:** KDE i18n/gettext pipeline; runtime behavior tied to AccessX features and Plasma notifications/shortcuts.
- **Integration role:** User-facing feedback for accessibility gestures and safety confirmations in desktop sessions.
- **Risks:** Several untranslated or fuzzy entries (e.g., screen reader toggle/category naming) and very old PO revision date vs recent POT date indicate drift; mistranslation risk on activation/deactivation prompts.
- **Study notes:** Validate placeholder ordering and consistency for multi-item activation/deactivation prompts; prioritize new shortcut/screen-reader strings.

### `sources/desktop/plasma-desktop/po/km/kcm_access.po`
- **Purpose:** Khmer localization for Accessibility KCM UI (QML + KCFG-backed settings): bell, keyboard filters, modifier keys, mouse navigation, screen reader, zoom/magnifier, invert, shake pointer, colorblindness correction.
- **Important symbols/config:** Numerous KCFG keys (`StickyKeys`, `SlowKeysDelay`, `Enabled`, etc.); heavy use of `@label/@option/@info` contexts; many `%1` unit suffix strings (`ms`, `min`, `px`).
- **Dependencies:** Plasma KCM framework, KWin effects, Orca (`orca --setup`, gsettings), Wayland/X11 capability distinctions.
- **Integration role:** Localized settings UI for modern accessibility stack and effect toggles.
- **Risks:** Large volume of empty `msgstr` means broad English fallback; fuzzy legacy carryover may mismatch new UX wording and accessibility semantics.
- **Study notes:** Highest-value pass is untranslated modern QML strings (especially tooltips and assistive explanations), plus unit/placeholder correctness.

### `sources/desktop/plasma-desktop/po/km/kcm_desktoppaths.po`
- **Purpose:** Khmer strings for Desktop Paths KCM (XDG user dirs like Desktop/Documents/Downloads/Videos/Pictures/etc.).
- **Important symbols/config:** Updated terminology (“folder” labels), `@info:tooltip` descriptions, and URL requester action text.
- **Dependencies:** Plasma settings UI + XDG directory path management.
- **Integration role:** Guides users when reassigning default save/open directories in session/file-manager workflows.
- **Risks:** Some fuzzy/outdated translations from older “path” wording; possible semantic mistakes in tooltips affecting user understanding.
- **Study notes:** Align legacy Khmer terms with current “folder” UX language and verify all category names are translated consistently.

### `sources/desktop/plasma-desktop/po/km/kcm_device_automounter.po`
- **Purpose:** Localization for removable-device automount KCM (login/attach behavior, remembered vs unknown devices, per-device overrides).
- **Important symbols/config:** Strings reference key policy toggles (`AutomountUnknownDevices`, per-device “On Login/On Attach”), UDI details, and “Forget Device”.
- **Dependencies:** Solid/hardware device model, automount policy storage, Plasma device handling.
- **Integration role:** Explains automount policy precedence and per-device state to users.
- **Risks:** Fuzzy translation around negation (“when this is not checked…”) can invert meaning; policy text is safety-sensitive.
- **Study notes:** Audit all boolean/negative-option phrasing first; mislocalized automount logic can cause real behavior confusion.

### `sources/desktop/plasma-desktop/po/km/kcm_kded.po`
- **Purpose:** Khmer localization for Background Services (`kded6`) manager KCM: start/stop/toggle startup loading and status messaging.
- **Important symbols/config:** Error strings with `%1`; filters for `All Services/Running/Not Running`; grouped service categories (startup vs load-on-demand).
- **Dependencies:** `kded6` service manager and Plasma KCM frontend.
- **Integration role:** Operational control plane for desktop background services.
- **Risks:** One typo-like source string (“saved changed”) and many fuzzy translations; inaccurate failure messages reduce diagnosability.
- **Study notes:** Verify action labels and status strings are distinct and unambiguous; prioritize runtime error translations.

### `sources/desktop/plasma-desktop/po/km/kcm_keyboard.po`
- **Purpose:** Localization for Keyboard KCM: model/layout selection, switching policy/shortcuts, repeat settings, preview, and layout management.
- **Important symbols/config:** Keybinding action names, `%1` dynamic layout labels, rich `@label/@option/@info` contexts, and mobile (`main_phone.qml`) variants.
- **Dependencies:** XKB layout/options model, Plasma shortcut system, keyboard preview app (`tastenbrett`).
- **Integration role:** Central UI text for input layout behavior across desktop/session/window scopes.
- **Risks:** Many untranslated modern strings; legacy/fuzzy entries may conflict with new “legacy shortcuts” and policy semantics.
- **Study notes:** Validate shortcut-related terminology carefully (main vs legacy vs last-used); ensure placeholders and accessibility labels are complete.

### `sources/desktop/plasma-desktop/po/km/kcm_smserver.po`
- **Purpose:** Khmer localization for Session Manager KCM: logout confirmation, session restore mode, ignored apps list, firmware/UEFI restart entry.
- **Important symbols/config:** KCFG entries (`confirmLogout`, `loginMode`, `excludeApps`) and explanatory text for app identifiers (`desktop file id` / X11 executable names).
- **Dependencies:** Plasma session restoration, launcher integration (`Save Session`), firmware restart capability.
- **Integration role:** Governs startup/restore user experience and shutdown/restart confirmation language.
- **Risks:** Several fuzzy strings on critical session behavior options; ambiguous translation could alter user expectations around restore semantics.
- **Study notes:** Prioritize radio-option clarity (“On last logout” vs “manual save” vs “empty session”) and firmware entry wording.

### `sources/desktop/plasma-desktop/po/km/kcm_solid_actions.po`
- **Purpose:** Localization for Solid device action editor (add/edit/remove custom actions triggered by device predicates).
- **Important symbols/config:** Predicate types (“Property Match”, conjunction/disjunction, interface match), command expansions (`%f`, `%d`, `%i`), validation error strings.
- **Dependencies:** Solid hardware framework, desktop action definitions, Qt UI forms.
- **Integration role:** Enables localized authoring of automations tied to storage/device conditions.
- **Risks:** Predicate and parameter terminology is technical; mistranslation can make rule logic unusable or misleading.
- **Study notes:** Ensure consistency between UI labels and predicate explanation sentences; preserve literal tokens (`%f/%d/%i`) exactly.

### `sources/desktop/plasma-desktop/po/km/kcmkclock.po`
- **Purpose:** Khmer localization for Date & Time KCM (manual time/date, timezone, and automatic sync/NTP-related failures).
- **Important symbols/config:** Error outputs from `main.cpp` (set NTP/time/timezone failures), date/time tab and auto-setting toggle.
- **Dependencies:** System time services (NTP/system clock), privilege-sensitive operations.
- **Integration role:** Communicates administrative actions/failures in system clock configuration.
- **Risks:** Outdated translation base vs current POT; untranslated error strings reduce supportability in localized environments.
- **Study notes:** Focus on failure messages first (they are high-impact) and verify wording reflects modern service stack.

### `sources/desktop/plasma-desktop/po/km/kcmmouse.po`
- **Purpose:** Localization for Mouse/Pointer KCM on modern backend paths (notably Wayland/KWin backend and dynamic device handling).
- **Important symbols/config:** Device lifecycle/error strings (backend selection, load/save/default failures), extra-button binding workflow, pointer/scroll options.
- **Dependencies:** Backend-specific input stack (`kwin_wl`), device enumeration, Plasma settings UI.
- **Integration role:** User guidance and error reporting for per-device pointer configuration and button remapping.
- **Risks:** Many new strings are untranslated; runtime fault and disconnection messages will likely appear in English.
- **Study notes:** Prioritize backend/error-path translations and the extra-button binding dialog flow for usability.

### `sources/desktop/plasma-desktop/po/km/knetattach.po`
- **Purpose:** Khmer localization for Network Folder Wizard (`knetattach`) to create/connect remote locations (WebDAV/SSH/FTP/SMB).
- **Important symbols/config:** Protocol-specific setup instructions, connect/save action labels, and connection-failure text.
- **Dependencies:** KDE network I/O stack (KIO protocols) and wizard UI.
- **Integration role:** Onboarding flow for mounting/connecting remote network folders from desktop.
- **Risks:** Mostly older translation set; may lag newer protocol wording or security phrasing (encryption, encoding).
- **Study notes:** Validate protocol names and user guidance strings for clarity; ensure button text matches current wizard behavior.

