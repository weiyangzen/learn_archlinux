# Research: sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.cameraindicator.po

Source group: `group-012703-80cc483d9c3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/ar/kcm_users.po`
- **Purpose:** Arabic localization for Plasma Users KCM (account management, password changes, avatar, fingerprint enrollment, account deletion flows).
- **Important symbols/config:** Rich `msgctxt` usage (`@action:button`, `@info`, `@label:tooltip`), many security-sensitive strings (admin account constraints, logged-in-user deletion warnings), fingerprint workflow prompts from `fingerprintmodel.cpp` and QML.
- **Dependencies:** Tied to `src/ui/*.qml`, `user.cpp`, `usermodel.cpp`, `fingerprintmodel.cpp`; uses KDE i18n + KUIT markup (`<nl/>`, `%1` placeholders).
- **Integration role:** User-facing text for System Settings user module; directly affects clarity of auth/account safety operations.
- **Risks:** Large catalog increases placeholder/markup mismatch risk; some phrasing quality/grammar inconsistencies can reduce UX confidence in security actions.
- **Study notes:** Prioritize review of destructive-action strings and placeholder integrity; verify obsolete (`#~`) entries are intentionally retired.

### `sources/desktop/plasma-workspace/po/ar/kcm_wallpaper.po`
- **Purpose:** Arabic strings for Wallpaper KCM UI.
- **Important symbols/config:** Minimal set (`Wallpaper`, `Set for all screens`, wallpaper type label, “Get New Plugins…”).
- **Dependencies:** `ui/main.qml` only.
- **Integration role:** Core desktop personalization entry-point text.
- **Risks:** Small file, low technical risk; translation freshness looks recent.
- **Study notes:** Validate terminology consistency for “plugins” and “screens” with other Arabic Plasma modules.

### `sources/desktop/plasma-workspace/po/ar/kcminit.po`
- **Purpose:** Arabic localization for `kcminit` startup module runner CLI/help.
- **Important symbols/config:** Program description and command-line option texts; translator metadata is very old.
- **Dependencies:** `main.cpp` messages for startup module listing and module invocation.
- **Integration role:** Mainly diagnostics/CLI-facing startup behavior text.
- **Risks:** **High staleness** (`PO-Revision-Date: 2008`) versus modern POT date; likely untranslated new strings elsewhere.
- **Study notes:** Candidate for modernization pass and terminology refresh.

### `sources/desktop/plasma-workspace/po/ar/kded_devicenotifications.po`
- **Purpose:** Arabic notifications for display/USB connect-disconnect events.
- **Important symbols/config:** Notification titles (`@title:notifications`) plus generic/device-specific body strings (`%1`).
- **Dependencies:** `devicenotifications.cpp` in KDED module.
- **Integration role:** Real-time hardware event UX.
- **Risks:** Short strings; main risk is tense/consistency across connected/removed variants.
- **Study notes:** Ensure `%1` grammar works for varied device names.

### `sources/desktop/plasma-workspace/po/ar/kded_donationmessage.po`
- **Purpose:** Arabic strings for KDE donation reminder notification.
- **Important symbols/config:** Notification title/body and short action buttons (“Donate…”, “No Thanks”).
- **Dependencies:** `donationmessage.cpp`.
- **Integration role:** Periodic community/funding prompt in desktop session.
- **Risks:** Tone sensitivity; action labels must stay concise.
- **Study notes:** Keep CTA wording short to fit notification buttons.

### `sources/desktop/plasma-workspace/po/ar/kded_geotimezoned.po`
- **Purpose:** Arabic strings for automatic geolocation-based timezone updates.
- **Important symbols/config:** OSD-short contexts, refresh-in-progress error, invalid timezone error.
- **Dependencies:** `geotimezonemodule.cpp`.
- **Integration role:** User feedback for background timezone adjustments.
- **Risks:** OSD brevity constraints can conflict with Arabic readability.
- **Study notes:** Re-check short-form OSD strings on narrow displays.

### `sources/desktop/plasma-workspace/po/ar/kfontinst.po`
- **Purpose:** Large Arabic catalog for KDE Font Installer/Manager (install, preview, groups, duplicate scan, backend errors, KIO fonts integration).
- **Important symbols/config:** Extensive pluralized entries, many confirmation/error dialogs, technical taxonomy from `UnicodeBlocks.h`/`UnicodeScripts.h`, KUIT/HTML-marked help text, backend daemon error mapping.
- **Dependencies:** `apps/*`, `kcmfontinst/*`, `kio/KioFonts.cpp`, `lib/*`, `viewpart/*`.
- **Integration role:** Full translation layer for font administration workflow across GUI + backend interaction.
- **Risks:** Very high complexity: placeholder/plural-form correctness, technical term consistency, old legacy/obsolete strings (`#~`) could diverge from current UX language.
- **Study notes:** High-priority QA file; test plural branches and rich-text markup rendering.

### `sources/desktop/plasma-workspace/po/ar/kio_applications.po`
- **Purpose:** Arabic strings for `applications:/` KIO worker labels/errors.
- **Important symbols/config:** Root names (“Applications”, “Programs”) and unknown-folder error.
- **Dependencies:** `kio_applications.cpp`.
- **Integration role:** File manager virtual location labeling.
- **Risks:** Old revision date (2008) suggests possible outdated style.
- **Study notes:** Quick refresh candidate; ensure terms align with modern Plasma menus.

### `sources/desktop/plasma-workspace/po/ar/kio_desktop.po`
- **Purpose:** Arabic localization for `desktop:/` KIO worker.
- **Important symbols/config:** Single core label “Desktop Folder”.
- **Dependencies:** `kio_desktop.cpp`.
- **Integration role:** Virtual desktop path naming.
- **Risks:** Very low functional risk.
- **Study notes:** Keep naming consistent with Dolphin/Plasma shell terminology.

### `sources/desktop/plasma-workspace/po/ar/klipper.po`
- **Purpose:** Large Arabic catalog for Klipper clipboard manager (settings UI, actions, regex command rules, QML history UI, KConfig labels).
- **Important symbols/config:** Heavy `msgctxt` usage, pluralized “entries/seconds”, command pattern docs, `%s/%0..%9` substitution explanations, clipboard-selection behavior options.
- **Dependencies:** `configdialog.cpp`, `editactiondialog.cpp`, `editcommanddialog.cpp`, `historymodel.cpp`, `klipper.cpp`, `klipper.kcfg`, QML files.
- **Integration role:** Defines clipboard UX, automation commands, and safety confirmations.
- **Risks:** High risk for semantic errors in technical explanations and reversed meanings in option descriptions; many obsolete entries indicate historical churn.
- **Study notes:** Validate option semantics carefully (especially selection vs clipboard behaviors).

### `sources/desktop/plasma-workspace/po/ar/krdb.po`
- **Purpose:** Arabic string for generated resource DB header comment.
- **Important symbols/config:** Minimal one multiline template with `%1`.
- **Dependencies:** `krdb.cpp`.
- **Integration role:** Cosmetic/generated file annotation.
- **Risks:** Negligible.
- **Study notes:** No major research depth needed beyond placeholder preservation.

### `sources/desktop/plasma-workspace/po/ar/krunner.po`
- **Purpose:** Arabic localization for KRunner app and RunCommand QML UI.
- **Important symbols/config:** CLI options (`-c`, plugin filtering/listing), placeholder search text, configure/pin actions, recent query labels.
- **Dependencies:** `main.cpp`, `view.cpp`, `qml/RunCommand.qml`.
- **Integration role:** Command/search launcher user text and command-line discoverability.
- **Risks:** Small-medium; plugin terminology consistency matters.
- **Study notes:** Check wording around “plugin” vs “addon” used elsewhere.

### `sources/desktop/plasma-workspace/po/ar/ksecretprompter.po`
- **Purpose:** Arabic strings for wallet unlock/create password prompt service.
- **Important symbols/config:** Security prompt titles/labels with `<resource>%1</resource>`, app metadata.
- **Dependencies:** `src/ksecretprompter.cpp`, `src/main.cpp`.
- **Integration role:** Authentication UX for secret storage (KWallet-related flows).
- **Risks:** Security messaging clarity is critical; typo-level issues can reduce trust.
- **Study notes:** Verify consistency with other wallet/password dialogs (`kcm_users`, wallet prompts).

### `sources/desktop/plasma-workspace/po/ar/ksmserver.po`
- **Purpose:** Arabic localization for Plasma session manager startup/logout/session resource warnings.
- **Important symbols/config:** Startup environment access errors, session-exit status, session-resource exhaustion notifications with executable lists.
- **Dependencies:** `logout.cpp`, `main.cpp`, `server.cpp`.
- **Integration role:** Core session lifecycle diagnostics and user warnings.
- **Risks:** Mixed old/new wording due to long-lived file; notification clarity impacts troubleshooting.
- **Study notes:** Focus on resource-exhaustion messages and `%1` list readability.

### `sources/desktop/plasma-workspace/po/ar/libkicker.po`
- **Purpose:** Arabic strings for launcher/menu infrastructure (favorites, recent usage, system actions, app actions).
- **Important symbols/config:** Action labels (pin, add to panel, forget), category labels (`Favorites`, `Power / Session`), system action verbs from `systementry.cpp`.
- **Dependencies:** `actionlist.cpp`, `appentry.cpp`, `appsmodel.cpp`, `rootmodel.cpp`, `systementry.cpp`, etc.
- **Integration role:** Shared text backbone for app launcher widgets/menus.
- **Risks:** High visibility; inconsistent verb forms can fragment UX across menus.
- **Study notes:** Audit action-verb consistency with Plasma shell context menus.

### `sources/desktop/plasma-workspace/po/ar/libkmpris.po`
- **Purpose:** Arabic localization for global media control shortcuts.
- **Important symbols/config:** Shortcut category/title strings for play/pause, next/prev, seek ±5s/±30s, volume.
- **Dependencies:** `kded/mprisservice.cpp`.
- **Integration role:** Names shown in shortcut settings and media control UI.
- **Risks:** Low; ensure concise labels for shortcut editor.
- **Study notes:** Keep time-unit wording uniform across seek actions.

### `sources/desktop/plasma-workspace/po/ar/libkworkspace.po`
- **Purpose:** Arabic strings for display manager/session location descriptions.
- **Important symbols/config:** Session formatting patterns (`%1: %2`, `%1 (%2)`), TTY/X login descriptors.
- **Dependencies:** `kdisplaymanager.cpp`.
- **Integration role:** User/session identification text in switch-user/session tools.
- **Risks:** Older revision date may hide style drift.
- **Study notes:** Check technical term rendering for TTY and remote X sessions.

### `sources/desktop/plasma-workspace/po/ar/libnotificationmanager.po`
- **Purpose:** Arabic localization for notification manager core, especially job/progress texts and unread summaries.
- **Important symbols/config:** Dense pluralized progress templates (“%2 of %1 files”), Do Not Disturb summary pluralization, action button labels.
- **Dependencies:** `abstractnotificationsmodel.cpp`, `job_p.cpp`, `jobsmodel.cpp`, `notifications.cpp`.
- **Integration role:** Shared notification phrasing across file jobs and system summaries.
- **Risks:** **Plural correctness critical**; ambiguous “item/file” mappings can mislead progress UI.
- **Study notes:** Validate all six Arabic plural branches in live job scenarios.

### `sources/desktop/plasma-workspace/po/ar/oom_notifier.po`
- **Purpose:** Arabic OOM-kill notification strings.
- **Important symbols/config:** Distinguishes app vs background service termination; restart action label.
- **Dependencies:** `module.cpp`.
- **Integration role:** Memory-pressure user guidance after kernel OOM intervention.
- **Risks:** Message must clearly attribute cause to kernel memory shortage (not app bug alone).
- **Study notes:** Good candidate for UX testing under simulated low-memory events.

### `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.activitybar.po`
- **Purpose:** Arabic strings for Activity Bar applet.
- **Important symbols/config:** Activity switch action with `%1`, menu entries for Activity Manager/configuration.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Desktop activity switching/access.
- **Risks:** Low.
- **Study notes:** Confirm keyboard/menu accelerator rendering (`&`) in Arabic UI.

### `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.analogclock.po`
- **Purpose:** Arabic localization for Analog Clock applet config + tooltip.
- **Important symbols/config:** Appearance/general settings, seconds hand/time zone toggles, tooltip with `%1/%2`.
- **Dependencies:** `qml/config*.qml`, `qml/main.qml`.
- **Integration role:** Time widget UI text.
- **Risks:** Very low.
- **Study notes:** Validate tooltip punctuation/formatting in RTL context.

### `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.appmenu.po`
- **Purpose:** Arabic strings for global application menu applet.
- **Important symbols/config:** Search labels, appearance options (single button/full menu/cross-screen menus), usage tip.
- **Dependencies:** `appmenumodel.cpp`, QML config + delegate.
- **Integration role:** Window-integrated menu discovery and configuration.
- **Risks:** Small-medium; option phrasing must stay unambiguous.
- **Study notes:** Compare “single button” phrasing with actual behavior in applet.

### `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.calendar.po`
- **Purpose:** Arabic localization for calendar applet settings.
- **Important symbols/config:** Week number visibility, compact icon mode choices.
- **Dependencies:** `qml/configGeneral.qml`.
- **Integration role:** Calendar widget personalization.
- **Risks:** Old revision date; low functional scope.
- **Study notes:** Ensure week-number wording matches regional expectations.

### `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.cameraindicator.po`
- **Purpose:** Arabic strings for camera usage indicator applet.
- **Important symbols/config:** Device status states (Active/Idle/Error/etc.), tooltip pluralization for camera count.
- **Dependencies:** `qml/FullRepresentation.qml`, `qml/main.qml`.
- **Integration role:** Privacy/sensor-usage transparency in panel.
- **Risks:** Plural wording for camera count should be checked for naturalness.
- **Study notes:** Validate status labels in constrained panel widths.

### `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.clipboard.po`
- **Purpose:** Arabic strings for Clipboard applet shell UI.
- **Important symbols/config:** “Clipboard Contents”, empty state, clear history, configure action.
- **Dependencies:** `qml/main.qml`.
- **Integration role:** Lightweight front-end around Klipper history.
- **Risks:** Old revision date compared to recent POT; may miss newer strings.
- **Study notes:** Compare with `klipper.po` for terminology alignment.

### `sources/desktop/plasma-workspace/po/ar/plasma_applet_org.kde.plasma.devicenotifier.po`
- **Purpose:** Arabic localization for Device Notifier applet (mount/open/eject/safe remove, repair/check errors, status and failures).
- **Important symbols/config:** Many short action labels, status microcopy (“Checking…”, “Repairing…”, “Accessing…”), authorization and busy-device errors, blocked-unmount app list pluralization.
- **Dependencies:** `actions/*.cpp`, `messageinfo.cpp`, QML views.
- **Integration role:** Central removable-media interaction surface and safety messaging.
- **Risks:** High UX impact; short-status strings can become ambiguous, and grammar in plural/app-list messages must remain clear.
- **Study notes:** Test end-to-end scenarios: mount failure, busy unmount, repair flow, remove-all behavior.

