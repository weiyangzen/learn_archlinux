# Research: sources/desktop/powerdevil/po/nds/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013291-71400dec3589`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/nds/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Low Saxon (`nds`) localization catalog for the PowerDevil KCM (advanced power settings UI, profile configuration, durations, battery thresholds, actions).
- **Important symbols/configuration:** PO header has `Plural-Forms: nplurals=2; plural=n != 1;`, many `msgctxt` disambiguations (e.g., sleep variants, accessibility labels), Qt/KDE placeholders (`%1`), mnemonics (`&`), and plural entries (`msgid_plural`).
- **Dependencies:** Generated from C++/QML strings in `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `ui/*.qml`; consumed via KDE i18n/gettext at runtime.
- **Integration role:** Provides translated labels/tooltips/status text for System Settings power pages; directly affects usability and accessibility text in power policy editing.
- **Risks:** Large number of empty `msgstr` and some `#, fuzzy` entries imply frequent English fallback; old `PO-Revision-Date` (2011) vs recent POT date suggests translation drift; high placeholder/context density increases risk of grammar/semantic errors if updated without context checks.
- **Study notes:** Prioritize untranslated strings tied to safety/power actions (critical battery, suspend/shutdown choices), then accessibility contexts; verify `%1` and plural handling and accelerator conflicts in translated UI.

### `sources/desktop/powerdevil/po/nds/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Low Saxon localization for Plasma Battery/Power applet UI (battery state, inhibition controls, power profile controls, applet menu/actions).
- **Important symbols/configuration:** Modern strings include inhibition semantics (“block sleep/screen locking”), profile mode messaging, thermal/performance warnings, app-requested profile reasons, pluralized app counts; uses contexts for accessibility and concise UI copy.
- **Dependencies:** Strings sourced from QML (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`); runtime dependency on Plasma applet + power backends (`power-profiles-daemon`/TLP state exposure reflected in text).
- **Integration role:** User-facing status/controls in panel popup and tooltip; communicates power policy state, battery health, and safety/performance constraints.
- **Risks:** `PO-Revision-Date` is 2014 while POT is 2026, so newer features are likely mostly untranslated; fuzzy legacy translations may no longer match behavior; long warning/inhibition strings are sensitive to truncation and meaning loss.
- **Study notes:** Review translations for new inhibition and profile-management text first (high UX impact), then battery health/thermal warnings; validate plural forms and `%1/%2` ordering in reason strings.

### `sources/desktop/powerdevil/po/nds/plasma_runner_powerdevil.po`
- **Purpose:** Low Saxon localization for KRunner PowerDevil runner keywords, descriptions, and action labels (sleep/hibernate/hybrid/brightness commands).
- **Important symbols/configuration:** Keyword strings are functional triggers (e.g., `power`, `sleep`, `screen brightness <percent value>`), with context notes about required trailing spaces and placeholder placement; includes action/result text (“Set Brightness to %1%”).
- **Dependencies:** Extracted from `PowerDevilRunner.cpp`; consumed by KRunner matching/parsing and result rendering.
- **Integration role:** Controls discoverability and command invocation semantics in launcher search; translation quality can alter command match behavior in localized sessions.
- **Risks:** Untranslated or inaccurately translated keywords can reduce or break local-language command matching; formatting constraints (trailing space, placeholder at end) are easy to violate; old revision date (2010) indicates likely mismatch with current runner behavior.
- **Study notes:** Treat keyword entries as behavior-critical, not just cosmetic; confirm which tokens should remain English for compatibility vs localized aliases; verify `%` handling in brightness command/result strings.

### `sources/desktop/powerdevil/po/nds/powerdevil.po`
- **Purpose:** Core Low Saxon localization for PowerDevil daemon notifications, global shortcut names, battery/power event messaging, and app metadata.
- **Important symbols/configuration:** Covers shortcut category/action names, AC/battery transition notices, low/critical battery countdown actions, peripheral battery alerts, and contributor metadata; uses contexts for action buttons and suspend-mode distinctions.
- **Dependencies:** Strings originate in daemon/core C++ (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled action sources, brightness agents); displayed through KDE notification and shortcut systems.
- **Integration role:** Main runtime messaging layer for power events and user prompts; affects user decisions during low-power and thermal/power-source transitions.
- **Risks:** Mixed translated/untranslated and fuzzy entries can produce inconsistent UX during critical alerts; stale translation base (2014 vs POT 2026) raises semantic drift risk for renamed actions (“Sleep” vs “Suspend to RAM”, “Power Down” distinctions); action-button wording must remain unambiguous in emergency flows.
- **Study notes:** Audit critical-path strings first (battery critical countdown + immediate action buttons); ensure consistency across daemon, applet, and KCM terminology for sleep/hibernate/shutdown and AC/battery state language.

