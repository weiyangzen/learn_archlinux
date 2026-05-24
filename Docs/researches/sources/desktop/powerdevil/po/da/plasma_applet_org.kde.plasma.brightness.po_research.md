# Research: sources/desktop/powerdevil/po/da/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013245-4c8a665ac946`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/da/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Danish localization for the PowerDevil KCM (advanced power settings and per-profile configuration UI in System Settings).
- **Important symbols/config:** Uses gettext PO structure with `msgctxt`, plural pairs (`msgid_plural` + `msgstr[0/1]`), accelerators (`&`), and `Plural-Forms: nplurals=2; plural=n != 1;`.
- **Dependencies:** Source string anchors point to `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and multiple QML files (`ui/*.qml`), so correctness depends on upstream string IDs and placeholders like `%1`.
- **Integration role:** Provides localized labels/tooltips/warnings for battery thresholds, suspend actions, brightness timers, sleep modes, run-script conditions, and cross-link buttons to related settings pages.
- **Risks:** Contains `#, fuzzy` entries (e.g., main button label) and many long accessibility/status strings where wording drift can mislead; placeholder and accelerator mismatches can break UX consistency.
- **Study notes:** Large number of obsolete `#~` entries indicates major UI evolution; active catalog mixes legacy terminology (“slumre/standby/dvale”), worth consistency review across files.

## `sources/desktop/powerdevil/po/da/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Danish localization for the Plasma Battery/Power applet UI (status, inhibition controls, profile switching, and menu actions).
- **Important symbols/config:** Heavy use of contextual strings for accessibility (`accessible-only status text`), pluralized app-count messages, and power-profile states.
- **Dependencies:** Tied to QML components `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; runtime depends on power backend state, inhibition API, and profile daemon availability.
- **Integration role:** Drives user-facing status narration (charging/discharging/time remaining), inhibition explanations, manual block toggles, and profile activation/error messaging.
- **Risks:** Multiple `fuzzy` and some empty `msgstr` entries (untranslated) in newer inhibition/profile phrases can cause mixed-language UI; regulatory wording about energy consumption must stay intact.
- **Study notes:** Obsolete block is extensive and documents behavior redesign from older inhibition UX (“Block Again/Only this time”) to current allow/unblock flow.

## `sources/desktop/powerdevil/po/da/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Danish localization for the Plasma Brightness & Color applet (display/keyboard brightness, Night Light, dark mode/theme toggle).
- **Important symbols/config:** Status strings encode phase/state machine for Night Light (`Morning Transition`, `Day`, `Evening Transition`, `Night`) and temperature formatting (`%1K`).
- **Dependencies:** Bound to `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`; depends on display/keyboard backlight controls and color/night-light services.
- **Integration role:** Supplies labels/tooltips/actions for quick controls, status line narration, and configuration entry points.
- **Risks:** Some strings remain untranslated (`msgstr ""` for “Dark Mode”, “Switch to %1”, “Theme”), causing partial English UI; one fuzzy applet title suggests pending translation QA.
- **Study notes:** This catalog appears newer and smaller than battery/power catalogs; likely still catching up with recently added dark mode/theme features.

## `sources/desktop/powerdevil/po/da/plasma_runner_powerdevil.po`
- **Purpose:** Danish localization for the KRunner PowerDevil runner (search keywords + action descriptions for suspend/hibernate/brightness commands).
- **Important symbols/config:** Keyword strings are functional triggers (not just labels), including required trailing-space variants (`"screen brightness "` / `"dim screen "`), plus placeholder syntax (`<percent value>`, `%1%`).
- **Dependencies:** Mapped to `PowerDevilRunner.cpp` entries; behavior depends on KRunner query parsing and PowerDevil action availability.
- **Integration role:** Enables localized command discovery and execution text for power and brightness operations directly from runner search.
- **Risks:** Keyword translation quality directly affects command matching usability; mixed-case/localization of command grammar may reduce discoverability; fuzzy legacy remnants indicate past command-set churn.
- **Study notes:** Obsolete entries show removed features (power profiles/CPU governor keywords), useful when auditing regressions in runner capability scope.

## `sources/desktop/powerdevil/po/da/powerdevil.po`
- **Purpose:** Core Danish localization for the PowerDevil daemon/service: notifications, device battery alerts, shutdown/hibernate/sleep countdown actions, and global shortcut labels.
- **Important symbols/config:** Includes translator metadata, action-category strings, device-type-specific low-battery notifications, and interactive critical-battery actions (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
- **Dependencies:** Anchored to core C++ files (`powerdevilcore.cpp`, `powerdevilapp.cpp`, controller and bundled action sources); relies on hardware/backends (AC, battery, Bluetooth peripherals, brightness controllers).
- **Integration role:** Provides runtime system notifications and shortcut names seen across desktop session and settings integration.
- **Risks:** Several active `fuzzy` lines and some empty translations in newer notification variants can cause inconsistent language; `%1/%2` placeholder handling is critical for device names/percentages.
- **Study notes:** Very large obsolete section captures historical KDE4-era functionality and terminology; useful for migration archaeology but not active runtime behavior.

