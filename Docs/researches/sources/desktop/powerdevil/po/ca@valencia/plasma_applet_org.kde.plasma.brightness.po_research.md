# Research: sources/desktop/powerdevil/po/ca@valencia/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013242-2b9a11846654`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/ca@valencia/kcm_mobile_power.po`

- **Purpose:** Catalan (Valencian) localization for the mobile power KCM UI (battery info, usage graph, device battery labels, screen/suspend timers, power profile selector).
- **Important symbols/configuration:** PO header metadata (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Plural-Forms: nplurals=2; plural=n != 1;`), translated `msgctxt` variants for power profiles and formatted placeholders like `%1 %`, `%1%`.
- **Dependencies:** Strings are sourced from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML views (`ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`); runtime depends on KDE i18n loading for locale `ca@valencia`.
- **Integration role:** Provides end-user text for the mobile-focused power settings surfaces in PowerDevil; keeps terminology aligned with other power modules.
- **Risks:** Placeholder/context mismatch (`%1`, `%2`, `%`) would break runtime formatting; battery-state wording must stay consistent across modules to avoid UX confusion.
- **Study notes:** Good reference for battery technology vocabulary and concise timer phrases used in KDE power UI.

## `sources/desktop/powerdevil/po/ca@valencia/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Localization for the main Power Management profiles/configuration KCM, including advanced settings, battery thresholds, suspend modes, brightness behavior, and script execution conditions.
- **Important symbols/configuration:** Extensive use of `msgctxt` for accessibility labels and UI roles (`@label:combobox`, `@accessible:name`, `@info:status`), pluralized time units, and accelerator markers (`X-Accelerator-Marker: &`).
- **Dependencies:** Backed by C++ models (`PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `PowerKCM.cpp`) plus many QML forms (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role:** This is the largest translation surface for policy editing; it bridges daemon capabilities to user-configurable profiles (AC/Battery/Low Battery).
- **Risks:** High regression surface from many similar strings (`Never`, custom durations, run-condition labels); accelerator collisions and long-string truncation warnings in contexts indicate layout sensitivity.
- **Study notes:** Strong source for understanding full policy model: inactivity actions, lid/button behavior, charge-limiting, peripheral battery thresholds, and script hooks.

## `sources/desktop/powerdevil/po/ca@valencia/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Localization for Plasma’s battery/power applet (status text, inhibition controls, profile switching, warnings, menu actions).
- **Important symbols/configuration:** Rich state-dependent messaging (`Charging`, `Not present`, `%1 until fully charged`), inhibition reason templates, plural app-request notifications, and guidance/error text for power profiles.
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`); depends on power profile backend status (e.g., `power-profiles-daemon`, TLP interaction messaging).
- **Integration role:** User-facing runtime indicator/control point in the Plasma panel; reflects and manipulates PowerDevil daemon states in real time.
- **Risks:** Complex conditional phrasing can drift semantically; accessibility-only strings must remain synchronized with visible behavior; potentially stale translation (`PO-Revision-Date` predates `POT-Creation-Date`) may miss newer source strings.
- **Study notes:** Best file to map how applet communicates inhibition, profile requests from apps, and thermal/lap-detection performance restrictions.

## `sources/desktop/powerdevil/po/ca@valencia/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose:** Localization for the Brightness & Color applet (display/keyboard brightness, Night Light, dark mode toggle, keyboard color).
- **Important symbols/configuration:** Compact status taxonomy (`Suspended`, `Not enabled`, `Morning Transition`), percentage and Kelvin placeholders (`%1%`, `%1 K`), and action labels (`Configure…`, `Enable and Configure…`).
- **Dependencies:** QML files (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `KeyboardColorItem.qml`, `PopupDialog.qml`, `main.qml`) and KDE display/night-light subsystems.
- **Integration role:** Complements battery applet by exposing visual power-related controls and ambient color temperature status.
- **Risks:** Time/phase text must be precise to avoid user confusion; placeholder formatting around `%1` and units is sensitive.
- **Study notes:** Useful for studying cross-feature UX language consistency between brightness, night light, and theme switching.

## `sources/desktop/powerdevil/po/ca@valencia/plasma_runner_powerdevil.po`

- **Purpose:** Localization for KRunner power commands and descriptions (sleep/hibernate/hybrid, brightness commands).
- **Important symbols/configuration:** Keyword-centric `msgctxt` entries (`power`, `suspend`, `screen brightness ` with trailing space), command placeholder patterns (`screen brightness <percent value>`), and action result labels (`Set Brightness to %1%`).
- **Dependencies:** `PowerDevilRunner.cpp` string extraction; KRunner query parser behavior depends on exact keyword tokens.
- **Integration role:** Enables natural-language command discovery/execution for PowerDevil features via runner interface.
- **Risks:** Translation changes to keywords can reduce command discoverability; trailing-space keywords are fragile; file is likely outdated (`PO-Revision-Date` 2023 vs `POT-Creation-Date` 2025), so coverage drift is possible.
- **Study notes:** Critical file for understanding localization constraints where translated text doubles as command trigger vocabulary.

## `sources/desktop/powerdevil/po/ca@valencia/powerdevil.po`

- **Purpose:** Core daemon localization for PowerDevil itself: shortcuts, notifications, battery-critical flows, AC/battery transitions, and daemon metadata.
- **Important symbols/configuration:** Global shortcut names, battery warning/critical countdown messages, action buttons (`Shut Down Now`, `Sleep Now`, `Cancel`), and translator metadata.
- **Dependencies:** Multiple core C++ sources (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness agents, controllers); tied to notification and shortcut subsystems.
- **Integration role:** Canonical translation file for daemon-level behavior and user notifications consumed by applets/KCM integrations.
- **Risks:** High-impact strings (critical battery actions) must remain unambiguous; `%1%` formatting and device-name placeholders must be preserved; terminology drift here propagates across the power UX.
- **Study notes:** Primary reference for operational lifecycle events: power-source changes, low/critical battery handling, and hardware-specific battery warnings.

