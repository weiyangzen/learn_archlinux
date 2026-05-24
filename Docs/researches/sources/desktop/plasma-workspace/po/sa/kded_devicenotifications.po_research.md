# Research: sources/desktop/plasma-workspace/po/sa/kded_devicenotifications.po

Source group: `group-012991-930829f30fab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/po/sa/freespacenotifier.po`
- **Purpose:** Sanskrit localization for low-disk-space notifier UI, config labels, and warning messages.
- **Important symbols/config:** `minimumSpace`, `minimumSpacePercentage`, `enableNotification`; actions like “Open in Filelight”, “Open in File Manager”, “Configure Warning…”.
- **Dependencies:** `freespacenotifier.cpp`, `freespacenotifier.kcfg`, `freespacenotifier_prefs_base.ui`, `module.cpp`; integrates with Filelight and file manager actions.
- **Integration role:** Supplies translated runtime warnings for root/home/partition low-space notifications and settings page text.
- **Risks:** Multiple `#, fuzzy` entries and some empty translations (`%`, long explanatory text) can cause mixed-language UI.
- **Study notes:** Check plural/placeholder ordering for `%1/%2/%3` in partition warnings and verify updated semicolon-style English source punctuation is reflected correctly.

## `sources/desktop/plasma-workspace/po/sa/kcm_autostart.po`
- **Purpose:** Localization for Autostart KCM (apps/scripts/systemd unit autostart management).
- **Important symbols/config:** Validation errors in `autostartmodel.cpp` (absolute URL, exists, readable), statuses in `unit.cpp` (`Running`, `Starting`, `Failed`), UI commands (`Add New`, `Login Script…`, `Logout Script…`).
- **Dependencies:** QML (`ui/main.qml`, `ui/entry.qml`), backend C++ (`autostartmodel.cpp`, `unit.cpp`), systemd + journal access.
- **Integration role:** Translates workflow for adding/removing autostart entries, controlling units, viewing logs.
- **Risks:** Some `fuzzy` and blank strings (e.g., accessible menu label) can weaken accessibility/localization completeness.
- **Study notes:** Verify consistent terminology for login/logout/pre-startup scripts and systemd unit state labels.

## `sources/desktop/plasma-workspace/po/sa/kcm_colors.po`
- **Purpose:** Localization for color scheme KCM, color scheme editor, and `plasma-apply-colorscheme` CLI.
- **Important symbols/config:** `colorScheme`, `accentColor`, `lastUsedCustomAccentColor`, `accentColorFromWallpaper`; install/remove/edit scheme flows; preview labels.
- **Dependencies:** C++ (`colors.cpp`, editor files, CLI tool), many Qt `.ui` forms, QML (`ui/main.qml`, `AccentColorUI.qml`), `.kcfg`.
- **Integration role:** Covers both interactive settings and command-line theme application/output.
- **Risks:** Several untranslated blanks and fuzzy entries in destructive action tooltips and warnings; huge surface area increases inconsistency risk.
- **Study notes:** Prioritize reviewing new accent/wallpaper logic strings and read-only/overwrite dialogs for correctness and UX clarity.

## `sources/desktop/plasma-workspace/po/sa/kcm_componentchooser.po`
- **Purpose:** Localization for default application chooser (browser, email, calendar, map, etc.).
- **Important symbols/config:** Component chooser prompts per category; overlay actions like “Open All in %1”, “Force All to Open in %1”, MIME mismatch warnings.
- **Dependencies:** `components/componentchooser*.cpp`, `applicationmodel.cpp`, QML overlay/main pages.
- **Integration role:** Translates core “default app” assignment and MIME-association conflict messaging.
- **Risks:** Blank calendar label translation and fuzzy calendar prompt indicate partial updates from newly added component types.
- **Study notes:** Validate terminology consistency across categories (`Internet`, `Multimedia`, `Documents`, `Utilities`, `Map`).

## `sources/desktop/plasma-workspace/po/sa/kcm_cursortheme.po`
- **Purpose:** Localization for pointer theme KCM and `plasma-apply-cursortheme`.
- **Important symbols/config:** `cursorTheme`/`cursorSize` renamed in source context to pointer wording; install/overwrite/remove theme strings; launch feedback settings.
- **Dependencies:** `kcmcursortheme.cpp`, `plasma-apply-cursortheme.cpp`, QML UI, `.kcfg` for cursor/taskbar timeout.
- **Integration role:** Bridges pointer theme management and launch-feedback behavior text.
- **Risks:** Ongoing cursor→pointer terminology migration leaves fuzzy entries; inconsistent quote style (“ ” vs " ").
- **Study notes:** Reconcile all legacy “cursor” translations with new “pointer” source language to avoid mixed UX wording.

## `sources/desktop/plasma-workspace/po/sa/kcm_desktoptheme.po`
- **Purpose:** Localization for Plasma Style (desktop theme) KCM and apply CLI.
- **Important symbols/config:** current style key `name` in `desktopthemesettings.kcfg`; install/remove/apply/list messages.
- **Dependencies:** `kcm.cpp`, `plasma-apply-desktoptheme.cpp`, QML main page.
- **Integration role:** Provides user-facing text for theme lifecycle operations and filtering by light/dark/compatibility.
- **Risks:** Some remove-related tooltips are untranslated/fuzzy; destructive actions may show English fallback.
- **Study notes:** Check parity with related theme modules (`icons`, `lookandfeel`, `cursortheme`) for consistent delete/install phrasing.

## `sources/desktop/plasma-workspace/po/sa/kcm_feedback.po`
- **Purpose:** Localization for KDE telemetry/user-feedback opt-in page.
- **Important symbols/config:** central-disable warning, anonymity/privacy explanation, “Read more” link text, “View sent data”.
- **Dependencies:** QML-only surface (`ui/main.qml`) with KUIT-rich text.
- **Integration role:** Communicates privacy model and controls for feedback levels.
- **Risks:** Main policy paragraph marked fuzzy and currently trimmed vs older text; possible loss of important disclosure details.
- **Study notes:** Verify KUIT tags and policy-link availability so privacy messaging remains legally and UX complete.

## `sources/desktop/plasma-workspace/po/sa/kcm_fonts.po`
- **Purpose:** Localization for font settings (families, AA, hinting, subpixel, forced DPI).
- **Important symbols/config:** font roles in `fontssettings.kcfg`; `forceFontDPI` on X11; subpixel/hinting enums in `kxftconfig.cpp`.
- **Dependencies:** backend `kxftconfig.cpp`, QML UI (`ui/main.qml`, `FontWidget.qml`), `.kcfg`.
- **Integration role:** Translates advanced rendering controls and safety warnings about scaling and tiny/huge fonts.
- **Risks:** Some new advisory strings are blank/fuzzy (“Display” font warning, tiny font guidance); potential missing safety hints.
- **Study notes:** Confirm technical terms (DPI, anti-aliasing, hinting) are translated consistently and remain understandable.

## `sources/desktop/plasma-workspace/po/sa/kcm_icons.po`
- **Purpose:** Localization for icon theme KCM.
- **Important symbols/config:** current icon theme key `Theme`; install archive validation/progress messages; remove constraints.
- **Dependencies:** `main.cpp`, QML main page.
- **Integration role:** User-facing text for icon theme discovery, install, and deletion eligibility.
- **Risks:** Some deletion tooltip strings are empty/fuzzy; may degrade clarity around why delete is disabled.
- **Study notes:** Align terminology with other theme KCMs to reduce cognitive switching.

## `sources/desktop/plasma-workspace/po/sa/kcm_lookandfeel.po`
- **Purpose:** Localization for Global Theme KCM and `lnftool`.
- **Important symbols/config:** `lookAndFeelPackage`, light/dark alternates, automatic day/night switching, idle-delay switching.
- **Dependencies:** `lookandfeelsettings.kcfg`, `tool/lnftool.cpp`, many QML dialogs/pages for preview/delete/snapshot/day-night.
- **Integration role:** Central orchestrator text for applying bundled appearance/layout settings and automation.
- **Risks:** Many new features have empty translations (day/night cycle, snapshot/save-current-theme flow), causing major partial localization.
- **Study notes:** High-priority file for translation completeness because it spans multiple critical workflows and destructive actions.

## `sources/desktop/plasma-workspace/po/sa/kcm_nightlight.po`
- **Purpose:** Localization for Night Light (blue light filter) settings.
- **Important symbols/config:** mode selector (always off/on/sunrise-sunset), day/night temperature sliders in Kelvin, transition status text.
- **Dependencies:** QML (`ui/main.qml`, `ui/DayNightView.qml`).
- **Integration role:** Communicates scheduling and warmth behavior to users.
- **Risks:** Several new labels are fuzzy/blank (“Sunrise and sunset”, “Configure…”), and many legacy strings are obsolete.
- **Study notes:** Ensure mode names are unambiguous and consistent with actual backend modes after UI simplification.

## `sources/desktop/plasma-workspace/po/sa/kcm_notifications.po`
- **Purpose:** Localization for notification system settings and per-app event controls.
- **Important symbols/config:** Do Not Disturb triggers (mirroring, screen sharing, fullscreen), popup behavior, history, badges, sounds, timeout indicator.
- **Dependencies:** backend (`kcm.cpp`, `sourcesmodel.cpp`) plus multiple QML pages (`main`, `ApplicationConfiguration`, `SourcesPage`, dialog).
- **Integration role:** Enables user control over global and app-specific notification policy.
- **Risks:** New button labels and options include untranslated/fuzzy entries; can affect navigation discoverability.
- **Study notes:** Validate wording around DND exception hierarchy (critical vs low priority) and tooltip accuracy.

## `sources/desktop/plasma-workspace/po/sa/kcm_regionandlang.po`
- **Purpose:** Localization for language/locale/regional-format KCM including package generation flows.
- **Important symbols/config:** binary dialects (IEC/JEDEC/SI), locale models, language order management, `locale-gen`/`localectl`/Ubuntu `check-language-support` error paths.
- **Dependencies:** multiple backend C++ models/helpers and QML pages for advanced language and region options.
- **Integration role:** Critical system configuration UX for language priority, number/time/currency formats, and locale generation state.
- **Risks:** Numerous fuzzy/new strings around package install errors and “system does not include …” placeholders; high correctness sensitivity.
- **Study notes:** Check parameterized error strings `%1 %2` and platform-specific messages for Debian/Ubuntu flows.

## `sources/desktop/plasma-workspace/po/sa/kcm_soundtheme.po`
- **Purpose:** Localization for sound theme selection and preview.
- **Important symbols/config:** fallback `FreeDesktop` theme metadata, install/archive validation states, “Enable notification sounds”.
- **Dependencies:** `kcm_soundtheme.cpp`, QML `ui/main.qml`.
- **Integration role:** Supplies text for previewing sample sounds and selecting/installing sound theme archives.
- **Risks:** Several status and dialog strings are currently untranslated (empty `msgstr`), reducing usability.
- **Study notes:** Prioritize completion of install-result and chooser-dialog strings; confirm plural handling for multi-theme installs.

## `sources/desktop/plasma-workspace/po/sa/kcm_style.po`
- **Purpose:** Localization for Qt application style and GTK style integration KCM.
- **Important symbols/config:** `widgetStyle`, icon visibility toggles, toolbar label policies; GTK theme archive validation.
- **Dependencies:** C++ (`kcmstyle.cpp`, `gtkpage.cpp`, `styleconfdialog.cpp`), QML pages, `stylepreview.ui`, `.kcfg`.
- **Integration role:** Covers both native Qt style controls and GTK theme selection/installation.
- **Risks:** Few direct gaps, but mixed transliteration of UI terms (“Combo box”, “Preview”) may feel inconsistent.
- **Study notes:** Verify consistency between effect popup labels and underlying kcfg key semantics.

## `sources/desktop/plasma-workspace/po/sa/kcm_users.po`
- **Purpose:** Localization for user/account management including passwords, avatars, account type, and fingerprint enrollment.
- **Important symbols/config:** fingerprint enrollment feedback matrix (all fingers, press/swipe), delete-user safeguards, KWallet password follow-up, account role constraints.
- **Dependencies:** backend `fingerprintmodel.cpp`, `user.cpp`, `usermodel.cpp`; many QML dialogs/pages.
- **Integration role:** Security-sensitive UI text for identity operations and biometric setup.
- **Risks:** New logged-in-user deletion warnings/tooltips include blank/fuzzy content; high impact if unclear.
- **Study notes:** Recheck long explanatory strings for precision and non-ambiguous destructive-action wording.

## `sources/desktop/plasma-workspace/po/sa/kcminit.po`
- **Purpose:** Localization for `kcminit` startup initialization CLI.
- **Important symbols/config:** app description, list-startup-modules option, run-specific-module option.
- **Dependencies:** `main.cpp` only; command-line utility context.
- **Integration role:** Minimal but important startup diagnostics/tooling text.
- **Risks:** Low; surface area is small.
- **Study notes:** Confirm transliteration of “Control Modules” remains recognizable to admin users.

## `sources/desktop/plasma-workspace/po/sa/kded_devicenotifications.po`
- **Purpose:** Localization for KDED hardware notifications (display/USB connect-disconnect).
- **Important symbols/config:** titles “Display Detected/Removed”, “USB Device Detected/Removed”, device-name placeholders `%1`.
- **Dependencies:** `devicenotifications.cpp` event notifier logic.
- **Integration role:** Real-time hardware status notifications.
- **Risks:** Fuzzy updates from “plugged/unplugged” to “connected/disconnected” may leave semantic inconsistencies.
- **Study notes:** Validate neutral wording for all transport types and keep `%1` placement intact.

## `sources/desktop/plasma-workspace/po/sa/kded_donationmessage.po`
- **Purpose:** Localization for KDE donation reminder notification.
- **Important symbols/config:** notification title/body, action buttons `Donate…` and `No Thanks`.
- **Dependencies:** `donationmessage.cpp` only.
- **Integration role:** Periodic fundraising UX messaging in system notifications.
- **Risks:** `Donate…` action is fuzzy; short CTA quality matters for click-through.
- **Study notes:** Keep button text concise and culturally natural while preserving urgency.

