# Research: sources/desktop/powerdevil/po/es/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013251-22da88ca4920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/es/kcm_mobile_power.po`
- **Purpose:** Spanish localization for the mobile power KCM UI (battery info, device list, screen timeout/suspend options, power profile selection).
- **Important symbols/configuration:** Time presets (`30 sec` … `Never`), power profiles (`Power Save`, `Balanced`, `Performance`), battery state/type taxonomies, percentage placeholders (`%1 %`, `%1%` source), sentence fragments used to build option labels (“Dim screen after”, etc.).
- **Dependencies:** `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`; KDE i18n extraction (`kde-format`, `msgctxt`).
- **Integration role:** Supplies strings for mobile-facing PowerDevil settings pages and battery detail views.
- **Risks:** Fragmented strings depend on correct runtime composition; placeholder/percent-spacing consistency must match UI expectations; profile naming differs from other files (`Balanceado` vs `Equilibrado` elsewhere), which can feel inconsistent.
- **Study notes:** Cross-check terminology consistency across all power-related applets/KCMs; validate `%1` placeholder rendering in graph/device summary contexts.

### `sources/desktop/powerdevil/po/es/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Spanish localization for desktop power profile configuration KCM, including advanced battery policy, suspend/display behavior, and script hooks.
- **Important symbols/configuration:** Models for power-button actions, sleep modes, power profiles, low/critical battery thresholds, battery charge limit controls, “Custom…” duration paths, command/script run conditions, extensive accessibility contexts.
- **Dependencies:** `PowerButtonActionModel.cpp`, `PowerKCM.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, multiple QML UIs (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role:** Text layer for the main desktop power-management settings workflow; drives labels, warnings, and related-settings navigation.
- **Risks:** High density of pluralized duration units and long caution strings (some marked length-sensitive); accelerator markers (`&`) and accessibility names must remain coherent; `PO-Revision-Date` (2025-11-21) is older than `POT-Creation-Date` (2026-02-07), suggesting potential update lag.
- **Study notes:** Audit untranslated/fuzzy entries against the 2026 POT; verify accelerator collisions in Spanish UI; test long strings in comboboxes marked “watch for string length”.

### `sources/desktop/powerdevil/po/es/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Spanish localization for Plasma battery/power tray applet, including battery status, inhibition controls, and power profile messaging.
- **Important symbols/configuration:** Battery state labels, remaining/charging-time strings, manual sleep/screen-lock block actions, app-level inhibition reason strings, power-profile status/failure/thermal constraints, middle-click/scroll hints.
- **Dependencies:** `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`.
- **Integration role:** User-facing runtime status and controls in the system tray; communicates policy state and application requests.
- **Risks:** Complex conditional phrasing with `%1/%2` placeholders and reason strings can degrade clarity if mismatched; regulatory-accessibility warning text must remain exact in intent; potential terminology drift across modules (`Fully Charged`/status variants).
- **Study notes:** Validate inhibition-state combinations in UI tests; ensure punctuation/placeholder output for `(%2)` messages is clean in all branches.

### `sources/desktop/powerdevil/po/es/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Spanish localization for Plasma brightness/color applet (display brightness, keyboard backlight/color, dark mode, Night Light).
- **Important symbols/configuration:** Brightness qualitative levels (`Off/Low/Medium/High/On`), percentage and Kelvin placeholders (`%1%`, `%1K`), Night Light state/phase timeline strings, “Configure…” entry points.
- **Dependencies:** `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `KeyboardColorItem.qml`, `PopupDialog.qml`, `main.qml`.
- **Integration role:** Provides tray applet text for real-time brightness/color controls and Night Light status messaging.
- **Risks:** Time-based transition strings rely on accurate placeholder substitution; minor text-quality issues can surface prominently (e.g., “clic centrar” appears likely typo); status-state mapping must stay consistent with backend state machine.
- **Study notes:** Run a quick linguistic QA pass on Night Light status/help text; verify `%1` formatting for locale time display in transition messages.

### `sources/desktop/powerdevil/po/es/plasma_runner_powerdevil.po`
- **Purpose:** Spanish localization for the PowerDevil KRunner plugin (suspend/hibernate actions and brightness commands).
- **Important symbols/configuration:** Search keywords (`power`, `suspend`, `dim screen`, etc.), keyword variants requiring trailing space, placeholder pattern `screen brightness <percent value>`, action labels/descriptions for suspend modes.
- **Dependencies:** `PowerDevilRunner.cpp`; KRunner keyword matching and action execution pipeline.
- **Integration role:** Enables discoverable natural-language power commands in launcher/search UI.
- **Risks:** Keyword translation directly affects discoverability; constraints like “should end with a space” are brittle; `%` formatting and `no-c-format` entries need careful handling.
- **Study notes:** Test query matching with localized keywords and trailing-space variants; confirm command examples still parse after translation.

### `sources/desktop/powerdevil/po/es/powerdevil.po`
- **Purpose:** Core Spanish localization for the PowerDevil daemon (global shortcuts, notifications, battery/power events, app metadata).
- **Important symbols/configuration:** Shortcut names for screen/keyboard brightness and power actions, battery low/critical countdown flows, AC plug/unplug notifications, external-device battery alerts, daemon metadata/credits.
- **Dependencies:** Core/backend C++ sources (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled action classes, brightness controllers/agents).
- **Integration role:** Primary runtime text for daemon-driven notifications and global power controls across Plasma.
- **Risks:** High-impact operational messages (critical battery auto-action in 60s) must remain unambiguous; consistency of sleep/hibernate terminology across KCM/applet/runner is important; device-type-specific alerts depend on correct placeholder/device-name composition.
- **Study notes:** Prioritize end-to-end terminology consistency audit across all PowerDevil PO files; verify critical-battery action labels/buttons align with actual configured backend behavior.

