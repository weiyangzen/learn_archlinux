# Research: sources/desktop/powerdevil/po/nl/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013293-06ce78f30abb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/nl/kcm_mobile_power.po`
- **Purpose:** Dutch localization for the Plasma Mobile power KCM UI (battery info, device battery list, screen timeout controls, suspend timing, power profile selector).
- **Important symbols/config:** Time presets (`30 sec`…`Never`), power profiles (`Power Save/Balanced/Performance`), battery state enums, technology enums, and `%1` percentage placeholders with/without spaces (`%1 %`, `%1%`).
- **Dependencies:** Strings map to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML pages (`BatteryPage.qml`, `Graph.qml`, `main.qml`); uses KDE i18n contexts (`msgctxt`) and Dutch plural rule metadata.
- **Integration role:** Provides runtime translations for mobile power settings and battery details in KDE Plasma Mobile.
- **Risks:** Placeholder/format mismatch (`%1%` vs `%1 %`), context-sensitive duplicates (`Unknown`, `Never`), and terminology consistency across battery tech names.
- **Study notes:** Verify parity with desktop power profile wording and keep QML sentence-fragment translations natural in composed UI lines.

### `sources/desktop/powerdevil/po/nl/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Dutch localization for desktop Power Management configuration KCM, including advanced battery thresholds and per-profile behavior (AC/Battery/Low Battery).
- **Important symbols/config:** Power button action model, sleep mode model, duration units with plural forms, battery level thresholds, charge limit settings, inactivity/screen-off/dim timings, script-run conditions, and many accessibility labels.
- **Dependencies:** `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and QML views (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role:** Supplies translated text for the main policy-editing surface users rely on to configure suspend, display power behavior, and automation hooks.
- **Risks:** High string-length pressure (explicit “watch for string length” notes), accelerator marker conflicts (`&`), plural correctness, and behavioral warnings that must remain semantically precise.
- **Study notes:** Audit consistency between status warnings and control labels; check old `#~` entries for potential regressions when upstream UI wording changes.

### `sources/desktop/powerdevil/po/nl/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Dutch localization for the Plasma Battery applet popup/tooltip/status text.
- **Important symbols/config:** Battery charging states, health warnings, remaining-time text, inhibition controls for sleep/screen lock, power profile mode/status text, and pluralized “applications requested mode” messages.
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`), KDE contexts for accessibility and action labels.
- **Integration role:** User-facing live status and controls in panel applet for battery, inhibition, and profile switching.
- **Risks:** Regulatory/accessibility phrasing constraints (energy-consumption warning), complex `%1/%2` placeholder composition, and nuanced differences between “blocking”, “allow”, and “unblock”.
- **Study notes:** Validate consistency with KCM terminology (e.g., Power Save/Balanced/Performance) and ensure app-reason strings remain clear with unknown app/reason cases.

### `sources/desktop/powerdevil/po/nl/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Dutch localization for the Brightness & Color applet (display brightness, keyboard backlight/color, dark mode toggle, night light).
- **Important symbols/config:** Brightness level labels (`Off/Low/Medium/High/On`), `%1%` and `%1K` placeholders, night light status/phase strings, and transition schedule/completion messages with time placeholders.
- **Dependencies:** QML files (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`).
- **Integration role:** Provides translated interactive controls and state narration for display color/brightness features in Plasma shell.
- **Risks:** Context collisions for “On/Off” across brightness and night light, time-placeholder clarity, and consistency between status-line vs button text.
- **Study notes:** Check that “Configure…”/“Enable and Configure…” wording aligns with other applets and preserves concise panel UX.

### `sources/desktop/powerdevil/po/nl/plasma_runner_powerdevil.po`
- **Purpose:** Dutch localization for the KRunner PowerDevil runner (power actions and brightness command queries).
- **Important symbols/config:** Localized trigger keywords (`power`, `suspend`, `hibernate`, `dim screen`, `screen brightness <percent value>`), action labels (`Sleep`, `Hibernate`, `Hybrid sleep`), and command-result strings (`Set Brightness to %1%`).
- **Dependencies:** `PowerDevilRunner.cpp`; relies on keyword matching behavior and formatted command hints.
- **Integration role:** Enables discoverable natural-language command execution from KRunner for suspend/hibernate/brightness operations.
- **Risks:** Translating keywords can affect command matching usability; trailing-space keyword entries are semantically important; mixed no-c-format and `%` tokens must remain exact.
- **Study notes:** Test localized query flows end-to-end in KRunner to ensure translated keywords still trigger expected results.

### `sources/desktop/powerdevil/po/nl/powerdevil.po`
- **Purpose:** Core Dutch localization for the PowerDevil daemon and shared power-management actions/notifications/shortcuts.
- **Important symbols/config:** Global shortcut names, daemon metadata text, battery low/critical notifications, AC plug/unplug notices, shutdown/hibernate/sleep countdown actions, device-type-specific battery alerts, and brightness shortcut labels.
- **Dependencies:** Broad C++ surface (`powerdevilcore.cpp`, bundled action classes, brightness controllers/agent, app entrypoint); integrates with notifications and global shortcut infrastructure.
- **Integration role:** Central i18n layer for runtime system-level power behavior and user alerts across KDE desktop.
- **Risks:** High-impact mistranslations for critical battery actions, `%1` placeholder correctness in alerts, and consistency of action verbs between daemon notifications and UI controls.
- **Study notes:** Prioritize verification of safety-critical strings (critical battery countdown + action buttons) and cross-file term consistency (`Sleep` vs `Suspend`, `Power Off` vs `Shut Down`).

