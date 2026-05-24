# Research: sources/desktop/powerdevil/po/pt_BR/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013302-ba8470e5c7e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/po/pt_BR/kcm_mobile_power.po`
- **Purpose:** Brazilian Portuguese localization for the mobile-oriented PowerDevil KCM (battery info, device list, screen/suspend timers, power profile labels).
- **Important symbols/config:** Uses `msgctxt` for disambiguation (e.g., power profile combobox labels), `%1` placeholders, and `Plural-Forms: nplurals=2; plural=(n > 1);`.
- **Dependencies:** `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML views (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`), plus KDE gettext/i18n tooling.
- **Integration role:** Feeds translated UI text in the Plasma settings module for mobile power management.
- **Risks:** Placeholder/context drift (`%1%` vs `%1 %`), terminology consistency across modules (e.g., “Suspender”, “Desligar”), and possible stale obsolete entries masking upstream string changes.
- **Study notes:** Good reference for battery technology/state vocabulary and short timer strings used across UX copy.

### FILE: `sources/desktop/powerdevil/po/pt_BR/kcm_powerdevilprofilesconfig.po`
- **Purpose:** pt_BR localization for advanced PowerDevil profile configuration KCM (AC/Battery/Low Battery behavior, suspend, lid, brightness, scripts, thresholds).
- **Important symbols/config:** Heavy use of `msgctxt` for accessibility/UI semantics, accelerator markers (`&`), plurals, and inline placeholders (`%1`, `"%1"` state names).
- **Dependencies:** C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, `PowerKCM`) and multiple QML config pages/dialogs.
- **Integration role:** Provides user-facing text for the main desktop power-policy editor, including warnings and cross-links to other KCM pages.
- **Risks:** High risk of accelerator collisions and placeholder ordering issues; long advisory text can overflow in tight layouts; custom-duration and script-trigger strings are sensitive to grammar/context.
- **Study notes:** This is the richest file for policy semantics and can be used as the canonical glossary for power-management UI wording.

### FILE: `sources/desktop/powerdevil/po/pt_BR/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Localization for the Plasma Battery applet (status, remaining time, inhibition controls, power profiles, notifications/tooltips).
- **Important symbols/config:** Extensive `msgctxt` coverage for accessibility and inhibition scenarios; plural forms for app-request counts; `%1/%2` interpolation for app names/reasons.
- **Dependencies:** QML components (`BatteryItem`, `InhibitionItem`, `PowerProfileItem`, `main.qml`, compact/expanded representations).
- **Integration role:** Drives text shown in panel popup, status messages, actions, and power-profile feedback in real time.
- **Risks:** Inhibition messaging has many near-duplicate variants that are easy to mistranslate; legal/regulatory phrasing (“higher energy consumption”) must remain intact; punctuation mismatch (e.g., “Motivo desconhecido” without period) may reduce consistency.
- **Study notes:** Key source for understanding user-visible behavior around manual/app sleep-blocking and performance/power-save requests.

### FILE: `sources/desktop/powerdevil/po/pt_BR/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** pt_BR strings for Brightness & Color applet (screen/keyboard brightness, Night Light, Dark Mode, keyboard color).
- **Important symbols/config:** Status taxonomy via `msgctxt` (“Suspended/Unavailable/Not running”), `%1%` and `%1K` placeholders, and action labels like “Configure…”.
- **Dependencies:** QML items (`BrightnessItem`, `NightLightItem`, `DarkModeItem`, `PopupDialog`, `main.qml`).
- **Integration role:** Supplies compact/expanded applet labels and status summaries for display and color controls.
- **Risks:** Time/phase strings (“morning/evening transition”) can be semantically subtle; typo-like phrasing exists (“clique com o botão do meio suspender…” missing “para”), which may affect UX quality.
- **Study notes:** Useful for consistency checks with battery applet terminology (status strings and action verbs).

### FILE: `sources/desktop/powerdevil/po/pt_BR/plasma_runner_powerdevil.po`
- **Purpose:** Localization for KRunner PowerDevil runner commands/keywords (sleep/hibernate/hybrid, brightness commands).
- **Important symbols/config:** Keyword-sensitive `msgctxt` entries, trailing-space keywords (`"screen brightness "`), and command pattern placeholders (`<percent value>`, `%1%`).
- **Dependencies:** `PowerDevilRunner.cpp` command parser/matcher and KRunner keyword matching behavior.
- **Integration role:** Determines discoverability and natural-language triggering of power actions in KRunner for pt_BR users.
- **Risks:** This file is likely stale (`PO-Revision-Date` 2024-03-14 vs POT 2025-11-17), so untranslated/new strings are a realistic risk; keyword translation quality directly affects command matching usability.
- **Study notes:** Treat as high-priority for sync audits because parser-oriented strings are behavior-critical, not just cosmetic.

### FILE: `sources/desktop/powerdevil/po/pt_BR/powerdevil.po`
- **Purpose:** Core daemon/service localization (global shortcuts, notifications, battery-critical flows, AC/battery transitions, device battery alerts).
- **Important symbols/config:** Mixed shortcut/action contexts (`@action:inmenu`), `%1/%2` device placeholders, and urgent warning/action copy (“Shut Down Now”, “Cancel”).
- **Dependencies:** Core C++ modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, brightness/keyboard controllers, bundled actions).
- **Integration role:** Supplies runtime text for daemon notifications and shortcut labels across Plasma power-management infrastructure.
- **Risks:** Critical-state messaging must preserve urgency and correctness; placeholder/context errors could misidentify devices; translation consistency with KCM/applet files is essential for trust.
- **Study notes:** Central file for operational semantics of PowerDevil behavior (critical battery timers, AC events, external-device battery warnings).

