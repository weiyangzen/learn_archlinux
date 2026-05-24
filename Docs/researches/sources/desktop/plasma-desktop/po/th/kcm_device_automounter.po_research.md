# Research: sources/desktop/plasma-desktop/po/th/kcm_device_automounter.po

Source group: `group-012330-928fada68383`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/th/kaccess.po`
- **Purpose:** Thai localization catalog for `kaccess` (Plasma accessibility runtime helper), mostly runtime notifications and confirmation dialogs for AccessX features (Sticky/Slow/Bounce/Mouse keys, modifier/lock-key state changes).
- **Important symbols/configuration:** References to `kaccess.cpp` message IDs, `%1..%4` placeholder-heavy activation/deactivation prompts, shortcut category naming (`Accessibility`), and action text like “Toggle Screen Reader On and Off”.
- **Dependencies:** Consumed by KDE i18n at runtime; string keys map directly to C++ sources (`kaccess.cpp`, `main.cpp`) and shortcut/category metadata.
- **Integration role:** User-facing feedback channel for keyboard accessibility gestures and state transitions; accuracy directly affects usability for assistive workflows.
- **Risks:** PO metadata is very old (`PO-Revision-Date: 2010`) versus recent POT date (2026); many untranslated or fuzzy entries remain, increasing mixed-language UI risk and possible ambiguity in critical confirmation dialogs.
- **Study notes:** Prioritize fuzzy/untranslated entries and placeholder correctness; verify Thai phrasing consistency for “active/inactive/locked” states across all modifier keys.

## FILE: `sources/desktop/plasma-desktop/po/th/kcm_access.po`
- **Purpose:** Thai localization for Accessibility System Settings KCM (`kcm_access`), including modern QML pages and multiple accessibility plugins/effects.
- **Important symbols/configuration:** Large coverage of `*.kcfg` labels and `ui/*.qml` strings (ActivationShortcuts, Bell, ScreenReader, Zoom/Magnifier, Invert, ColorblindnessCorrection, ShakeCursor, MouseNavigation, ModifierKeys, KeyboardFilters).
- **Dependencies:** Tied to KCM backend (`kcmaccess.cpp`) plus config schemas (`kcmaccessibility*.kcfg`), KWin effects toggles, and Orca integration/error messages.
- **Integration role:** Main localized UI for configuring accessibility behavior, notifications, gestures, visual/audible bell, screen reader, and effect-specific settings.
- **Risks:** High untranslated surface area (`msgstr ""` on many new entries), fuzzy legacy strings, and potential terminology drift between old Thai phrases and new feature names (Wayland/X11 caveats, plugin labels).
- **Study notes:** Audit by feature group; test plural/unit strings (`ms`, `min`, `px`) and accessibility context markers (`@info`, `@option`, `@label`) to avoid semantic mismatch in UI controls.

## FILE: `sources/desktop/plasma-desktop/po/th/kcm_desktoppaths.po`
- **Purpose:** Thai localization for Desktop Paths KCM (XDG user directories and related folder path settings).
- **Important symbols/configuration:** QML labels/tooltips for Desktop, Documents, Downloads, Videos, Pictures, Music, Public, Templates, Projects; action button “Choose new location”.
- **Dependencies:** Bound to `ui/main.qml` and `ui/UrlRequester.qml`; likely writes/reads user directory path config used broadly by Plasma apps.
- **Integration role:** Localized control surface for default save/open locations across desktop/session apps.
- **Risks:** Several fuzzy entries and old translation base (`Project-Id-Version: kcmkonq`), suggesting historical module reuse; stale wording could confuse modern terminology (e.g., “Videos folder” vs older “Movies” phrasing).
- **Study notes:** Validate consistency with current XDG folder naming in Thai and ensure tooltip intent matches modern behavior (especially public sharing and templates/projects semantics).

## FILE: `sources/desktop/plasma-desktop/po/th/kcm_device_automounter.po`
- **Purpose:** Thai localization for removable media automount KCM.
- **Important symbols/configuration:** Device list/help text, per-device automount toggles (“On Login”, “On Attach”), remembered/unknown-device behavior, and “Forget Device”.
- **Dependencies:** Strings map to `DeviceAutomounterKCM.ui` and `DeviceModel.cpp`; integrated with Solid/udisks-like device metadata (UDI display).
- **Integration role:** Localized policy UI controlling global and per-device automount behavior.
- **Risks:** Some fuzzy text and nuanced conditional logic in help strings; mistranslation could invert policy meaning (especially unknown-vs-remembered device option).
- **Study notes:** Recheck negation-sensitive sentences (“When this is not checked...”) and ensure Thai copy clearly distinguishes global policy from per-device overrides.

## FILE: `sources/desktop/plasma-desktop/po/th/kcm_kded.po`
- **Purpose:** Thai localization for background services manager KCM (`kded6` services control).
- **Important symbols/configuration:** Service start/stop failures, filtering/group labels (“All Services”, “Running”, “Not Running”), startup toggle descriptions, and kded-not-running status messages.
- **Dependencies:** C++ backend (`kcmkded.cpp`) + QML UI (`ui/main.qml`) + D-Bus/service manager interactions.
- **Integration role:** User-facing management of startup and on-demand Plasma background services.
- **Risks:** One apparent source typo surfaced in translatable text (“saved changed”); stale Thai catalog may not cover newer service-manager messaging, leading mixed English output.
- **Study notes:** Validate translated severity/status phrasing and action button labels for start/stop semantics to avoid operational mistakes.

## FILE: `sources/desktop/plasma-desktop/po/th/kcm_keyboard.po`
- **Purpose:** Thai localization for keyboard KCM (layouts, switching policies, key repeat, model selection, bindings, preview).
- **Important symbols/configuration:** Strings from `bindings.cpp`, `keyboardmodel.cpp`, `xkboptionsmodel.cpp`, `ui/main.qml`, `ui/Switching.qml`, `ui/LayoutDialog.qml`, `ui/KeyBindings.qml`, and mobile variant `main_phone.qml`.
- **Dependencies:** XKB model/layout infrastructure, shortcut system, and keyboard preview app (`tastenbrett`).
- **Integration role:** Central localized UI for keyboard hardware/model, layout cycling behavior, shortcut mapping, and repeat timing.
- **Risks:** Many fuzzy/untranslated modern entries; technical terms (legacy X11 shortcuts vs Wayland behavior) are easy to mistrender and can break user understanding of scope/policy.
- **Study notes:** Verify placeholder fidelity (`%1`) and plural forms; harmonize Thai terms for layout/switching scope (“all windows/current window/application”) across desktop and phone UIs.

## FILE: `sources/desktop/plasma-desktop/po/th/kcm_smserver.po`
- **Purpose:** Thai localization for session management KCM (logout confirmation, restore mode, ignored apps, firmware boot-to-setup).
- **Important symbols/configuration:** `smserversettings.kcfg` keys (`confirmLogout`, `shutdownType`, `loginMode`, `excludeApps`) and `ui/main.qml` firmware restart messaging.
- **Dependencies:** Session manager backend and system firmware restart request plumbing (UEFI/firmware setup pathway).
- **Integration role:** Controls session restore policy and shutdown/logout UX text; also exposes firmware-entry toggle on next restart.
- **Risks:** Mixed old/new semantics in translations; fuzzy entries may blur distinctions between “last logout”, “manually saved session”, and “empty session”.
- **Study notes:** Confirm ignored-app syntax guidance (desktop file IDs / X11 executable names) remains clear and technically accurate in Thai.

## FILE: `sources/desktop/plasma-desktop/po/th/kcm_solid_actions.po`
- **Purpose:** Thai localization for Solid device actions editor KCM (rule-based actions on hardware events).
- **Important symbols/configuration:** Action editing flow (`ActionEditor`), predicate types (property match, conjunction/disjunction, interface match), command placeholders (`%f`, `%d`, `%i`), and validation/error messages.
- **Dependencies:** Solid device interfaces, desktop action generation tooling (`DesktopFileGenerator.cpp`), predicate parsing (`PredicateItem.cpp`, `SolidActions.cpp`), Qt Designer `.ui` forms.
- **Integration role:** Localized authoring interface for custom device-triggered actions and conditions.
- **Risks:** Predicate/logic terminology is precision-sensitive; mistranslation can produce wrong user-authored conditions. Placeholder misuse in command help can break action execution expectations.
- **Study notes:** Prioritize technical consistency for boolean logic terms and parameter descriptions; check whether older Thai wording still matches current parser behavior.

## FILE: `sources/desktop/plasma-desktop/po/th/kcmkclock.po`
- **Purpose:** Thai localization for Date & Time KCM.
- **Important symbols/configuration:** UI strings in `dateandtime.ui`, explanatory text in `dtime.cpp`, and backend error messages in `main.cpp` (NTP/time/timezone set failures).
- **Dependencies:** System time services (NTP integration), privilege/escalation pathway for setting system clock/timezone, timezone viewer.
- **Integration role:** Localized system clock/timezone management and auto-time toggle experience.
- **Risks:** Old translation revision with newer backend errors likely untranslated; failures may surface in English during critical admin operations.
- **Study notes:** Reconcile terminology for auto-time vs manual set flows and ensure admin-permission guidance remains clear for non-root users.

## FILE: `sources/desktop/plasma-desktop/po/th/kcmmouse.po`
- **Purpose:** Thai localization for mouse/pointer KCM (modern Wayland-focused device settings plus extra-button bindings).
- **Important symbols/configuration:** Backend/device errors (`kwin_wl_backend.cpp`, `kcm.cpp`), main settings in `ui/main.qml`, and extra button mapping UI in `ui/bindings.qml`.
- **Dependencies:** KWin Wayland backend device introspection, input stack, and keybinding assignment flow for extra mouse buttons.
- **Integration role:** Localized control panel for per-device enablement, left/right swap, acceleration, scroll behavior, and advanced binding actions.
- **Risks:** Numerous new strings are untranslated; operational warnings (save/load errors, disconnect events) need clear Thai to prevent misconfiguration troubleshooting delays.
- **Study notes:** Validate technical clarity of latency/side-effect tooltips (e.g., middle-button drag scrolling interference) and preserve actionable phrasing in failure messages.

## FILE: `sources/desktop/plasma-desktop/po/th/knetattach.po`
- **Purpose:** Thai localization for Network Folder Wizard (`knetattach`) to create persistent remote-folder shortcuts/connections.
- **Important symbols/configuration:** Protocol-specific guidance and fields (WebDAV, SSH/FISH, FTP, SMB), server/port/folder/user/protocol/encryption options, and “Save & Connect”.
- **Dependencies:** KIO network protocols and wizard UI (`knetattach.ui`), C++ workflow logic in `knetattach.cpp`.
- **Integration role:** Onboarding UI for end users to register and connect remote shares/folders in Plasma file workflows.
- **Risks:** POT is newer than catalog revision; protocol labels and instruction text could be partially stale, especially around updated protocol naming.
- **Study notes:** Check consistency of connection instructions per protocol and ensure error message tone remains actionable when connection fails.

