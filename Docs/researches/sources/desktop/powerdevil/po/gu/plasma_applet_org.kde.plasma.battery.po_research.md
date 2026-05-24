# Research: sources/desktop/powerdevil/po/gu/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013263-d970bafeb375`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/gu/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Gujarati localization catalog for the Power Management KCM (advanced/profile configuration UI), including battery thresholds, suspend actions, display dim/off timings, and script-run conditions.
- **Important symbols/config:** PO header shows `Language: gu`, `Plural-Forms: nplurals=2; plural=(n!=1);`; many `msgctxt` disambiguations (`Suspend to RAM`, accessibility labels, combobox/button contexts); extensive pluralized time-unit strings (`millisecond...year`).
- **Dependencies:** Generated from C++/QML source strings (`PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `ui/*.qml`), consumed by KDE i18n tooling (`kde-format`).
- **Integration role:** Supplies runtime translations for System Settings power pages and their accessibility text/tooltips; affects user-facing safety-critical prompts (critical battery actions).
- **Risks:** Large number of empty `msgstr` entries and `fuzzy` entries; PO revision is very old (2010) vs POT 2026, so localization coverage/regression risk is high; plural/context mismatches could break clarity in time/action controls.
- **Study notes:** Obsolete `#~` blocks show major historical UI evolution from legacy profile editor to modern QML KCM; prioritize validating placeholders (`%1`) and accessibility contexts during update.

### `sources/desktop/powerdevil/po/gu/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Gujarati localization for Plasma battery/power tray applet UI, status text, inhibition controls, and power profile surface.
- **Important symbols/config:** State labels (`Charging`, `Discharging`, `Fully Charged`), inhibition semantics (`block sleep/screen locking`), profile labels (`Power Save/Balanced/Performance`), and plural app-request messages.
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`); interacts conceptually with power-profiles-daemon/TLP messaging reflected in strings.
- **Integration role:** Directly impacts panel tooltip/popup comprehension, policy transparency (manual/app inhibition), and profile-switch feedback in daily UX.
- **Risks:** Many untranslated/fuzzy strings and outdated translation revision (2008) against POT 2026-05-22; accessibility-only texts and regulatory wording (energy consumption notice) are sensitive to mistranslation/omission.
- **Study notes:** Contains both modern strings and extensive obsolete history; ensure `%1/%2` placeholder order and plural forms are preserved, especially for app-count and time/status lines.

### `sources/desktop/powerdevil/po/gu/plasma_runner_powerdevil.po`
- **Purpose:** Gujarati localization for the KRunner PowerDevil runner (power/suspend/brightness command discovery and action labels).
- **Important symbols/config:** Keyword-trigger strings (`power`, `suspend`, `sleep`, `hibernate`, `dim screen`, `screen brightness <percent value>`), action labels (`Set Brightness to %1%`), and descriptions for suspend modes.
- **Dependencies:** `PowerDevilRunner.cpp` command parsing relies on exact keyword text and spacing; PO includes context notes about placeholder position and trailing spaces.
- **Integration role:** Determines localized command discoverability and action text in KRunner; affects whether Gujarati users can trigger power actions via search terms.
- **Risks:** Empty translations for key keywords can reduce localized discoverability; special constraints (keyword ends with space, placeholder at end) are easy to break; old PO revision (2010) vs POT 2025.
- **Study notes:** This file is behavior-adjacent, not just cosmetic; verify parser expectations for translated keywords before broad localization changes.

### `sources/desktop/powerdevil/po/gu/powerdevil.po`
- **Purpose:** Main Gujarati catalog for PowerDevil daemon/core actions, notifications, global shortcuts, and device/battery event messaging.
- **Important symbols/config:** Shortcut/action names (`Turn Off Screen`, `Suspend`, `Hibernate`, brightness controls), runtime notifications (low/critical battery, AC plug/unplug, charging complete), and device-specific battery alerts.
- **Dependencies:** C++ sources across daemon/core/actions/controllers (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*.cpp`, brightness agents); KDE notification and shortcut systems.
- **Integration role:** Provides translated text for system-level power behavior, including urgent countdown prompts and actionable buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`).
- **Risks:** Safety-critical messaging must be precise; many entries are fuzzy/untranslated and PO date is old (2010) vs POT 2026-04-28; placeholder/context errors could mislead users during critical battery events.
- **Study notes:** Obsolete entries indicate migration from older KDE4-era wording to current architecture; prioritize validating critical battery flow strings and global shortcut names first.

