# Research: sources/desktop/powerdevil/po/tr/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013324-b60e3509e8a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/tr/kcm_mobile_power.po`

- **Purpose:** Turkish localization for the mobile PowerDevil KCM (battery info, screen timeout actions, suspend timing, and power profile labels).
- **Important symbols/config:**
  - Header: `Language: tr`, `Plural-Forms: nplurals=2; plural=(n > 1);`.
  - Time presets from `mobilepower.cpp` (`30 sec` … `Never`).
  - Profile options from `PowerProfileModel.cpp` (`Power Save`, `Balanced`, `Performance`).
  - QML UI strings for battery state/technology/device types.
  - Placeholder formats like `%1 %` and `%1%` with Turkish-specific ordering (`%​%1`).
- **Dependencies:** KDE i18n/gettext pipeline (`kde-format`, `msgctxt`, plural handling), tied to C++/QML IDs referenced in comments.
- **Integration role:** Supplies localized text for the mobile power settings UI shown by PowerDevil/Plasma Mobile.
- **Risks:**
  - Typo risk: `"Unknown battery"` translated as `"Bililnmeyen pil"` (spelling issue).
  - Placeholder/percent formatting must stay exact (`%1`, `%`), or runtime formatting breaks.
  - Mixed abbreviation style (`dak`, `min`) may reduce consistency.
- **Study notes:** Review translated battery technology terms and `%1` formatting consistency across other Turkish PowerDevil PO files.

## `sources/desktop/powerdevil/po/tr/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Turkish localization for advanced Power Management configuration KCM (AC/Battery profiles, suspend/power-button/lid behavior, brightness and script hooks).
- **Important symbols/config:**
  - Extensive `msgctxt` use for accessibility (`@accessible:name`), control type (`@label:combobox`), and warnings.
  - Rich pluralized duration units in `DurationPromptDialog.qml` and multiple `%1` time templates.
  - Includes profile actions (`Sleep`, `Hibernate`, `Hybrid sleep`, `Leave unchanged`) and “Custom…” entries.
  - Contains obsolete `#~` entries (historical strings).
- **Dependencies:** KDE KCM/QML UI text bindings; gettext plural/context rules; PowerDevil action models.
- **Integration role:** Localizes the main desktop power policy editor, including safety/energy warnings and cross-settings navigation buttons.
- **Risks:**
  - Header inconsistency: `POT-Creation-Date: 2026-02-07` vs `PO-Revision-Date: 2025-11-19` suggests sync lag.
  - Translator email typo domain (`îcloud.com`) appears in metadata.
  - Potential semantic mismatch: `ui/ProfileConfig.qml:745` source `"When inactive"` translated as `"Etkinken"` (opposite meaning).
- **Study notes:** Prioritize QA on behavior-critical strings (inactive/active, critical battery actions) and old/new string drift.

## `sources/desktop/powerdevil/po/tr/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Turkish localization for Plasma battery applet UI (status, inhibition controls, battery health, profile switching, notifications/tooltips).
- **Important symbols/config:**
  - Battery states (`Charging`, `Discharging`, `Fully Charged`, etc.) and `%1%` placeholders.
  - Inhibition UX (`Manually Block Sleep and Screen Locking`, `Unblock`, `Allow`) with accessibility-specific status lines.
  - Power profile strings and failure/availability messaging (`Automatic`, `Not available`, daemon/package guidance).
  - Pluralized app-request messages for performance/power-save mode.
- **Dependencies:** Plasma applet QML, PowerDevil inhibition/profile APIs, gettext context/plurals.
- **Integration role:** User-facing quick control surface for runtime power behavior and policy overrides.
- **Risks:**
  - Metadata lag: `POT-Creation-Date: 2026-05-22` vs `PO-Revision-Date: 2026-01-18` indicates untranslated/new strings likely.
  - Critical wording quality for EU energy-consumption warnings and app-blocking permission semantics.
  - Placeholder integrity (`%1`, `%2`) is essential for app name/reason interpolation.
- **Study notes:** Compare untranslated/fuzzy entries against latest POT; verify inhibition-action wording clarity in Turkish.

## `sources/desktop/powerdevil/po/tr/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose:** Turkish localization for Brightness & Color applet (display/keyboard brightness, Night Light, dark mode toggle).
- **Important symbols/config:**
  - Brightness level labels (`Off/Low/Medium/High/On`) and `%1%`/`%2%` placeholders.
  - Night Light status/phase taxonomy (`Suspended`, `Morning Transition`, `Night`, etc.).
  - Scheduling strings with time placeholder `%1`, and color temperature `%1K`.
- **Dependencies:** Plasma brightness applet QML modules (`NightLightItem`, `DarkModeItem`, `KeyboardColorItem`), KDE i18n formatting.
- **Integration role:** Localized strings for tray popup and status text influencing quick interactions (scroll/middle-click actions).
- **Risks:**
  - Potential swapped meaning:
    - `"Night Light evening transition scheduled for %1"` translated as *morning transition*.
    - `"Night Light morning transition scheduled for %1"` translated as *evening transition*.
  - Mixed punctuation/style may affect UI consistency in compact status messages.
- **Study notes:** Audit transition-related translations first; these are easy to invert and directly affect user interpretation.

## `sources/desktop/powerdevil/po/tr/plasma_runner_powerdevil.po`

- **Purpose:** Turkish localization for KRunner power plugin keywords/actions (sleep/hibernate/hybrid sleep/brightness commands).
- **Important symbols/config:**
  - Search keywords (`power`, `suspend`, `to ram`, `screen brightness `, `dim screen `).
  - Action descriptions and command templates (`screen brightness <percent value>`).
  - `%1%` placeholder for “Set Brightness to %1%”.
- **Dependencies:** KRunner plugin command parser; gettext context notes are especially important because these are typed keywords.
- **Integration role:** Enables Turkish-language discoverability and invocation of power actions from launcher/search.
- **Risks:**
  - Old translation metadata (`PO-Revision-Date: 2023-09-07`) vs newer POT (`2025-11-17`) suggests stale coverage.
  - Trailing-space keywords must be preserved exactly (`"screen brightness "`, `"dim screen "`), or parsing behavior changes.
- **Study notes:** Validate keyword ergonomics in Turkish input flow and confirm updated source strings since 2023 are covered.

## `sources/desktop/powerdevil/po/tr/powerdevil.po`

- **Purpose:** Core Turkish localization for PowerDevil daemon and global actions (notifications, battery warnings, shortcuts, daemon metadata).
- **Important symbols/config:**
  - Shortcut/action names (`Turn Off Screen`, `Suspend`, `Hibernate`, brightness step actions).
  - Core runtime notifications (`Battery Low/Critical`, AC plug/unplug, charging complete).
  - Timed critical actions and buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
  - Device-specific low-battery titles (mouse/keyboard/phone/Bluetooth).
- **Dependencies:** PowerDevil core C++ components (`powerdevilcore.cpp`, action controllers, screen brightness agent), KDE notification/action framework.
- **Integration role:** Provides localized operational messaging across daemon events, OSD/notifications, and global shortcut categories.
- **Risks:**
  - High-impact strings (critical battery countdown/actions) require precise semantics; mistranslation can affect user safety/data-loss risk.
  - Consistency risk across similar percent-notification templates (`%1% Remaining`) across different device types.
- **Study notes:** Cross-check this file against applet/KCM wording to keep policy and runtime messages aligned (e.g., sleep vs hibernate terminology).

