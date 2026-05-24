# Research: sources/desktop/powerdevil/po/eo/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013250-a3601e401e24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/powerdevil/po/eo/kcm_mobile_power.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/eo/kcm_mobile_power.po)
- **Purpose:** Esperanto localization for the mobile PowerDevil KCM UI (battery info, screen timeout/suspend controls, power profile labels).
- **Important symbols/config:** Standard PO header (`Language: eo`, `Plural-Forms: nplurals=2; plural=n != 1;`), source bindings to `mobilepower.cpp`, `PowerProfileModel.cpp`, and multiple `ui/*.qml` files.
- **Dependencies:** KDE i18n/gettext pipeline; runtime strings consumed by QML/C++ in plasma-mobile PowerDevil modules.
- **Integration role:** Provides translated labels/status text for mobile battery and power settings pages.
- **Risks:** Several empty `msgstr` entries remain (notably `"Power Save"`, `"Balanced"`, `"Performance"`, `"Power Profile"`/`"Power profile"`), causing mixed-language UI.
- **Study notes:** Verify profile-related context strings (`msgctxt @option:combobox`, `@label:combobox`) are translated consistently across mobile and desktop PO catalogs.

## [sources/desktop/powerdevil/po/eo/kcm_powerdevilprofilesconfig.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/eo/kcm_powerdevilprofilesconfig.po)
- **Purpose:** Esperanto localization for desktop Power Management KCM profile/global configuration (AC/Battery/Low Battery behavior, suspend, display, scripts, battery thresholds).
- **Important symbols/config:** Extensive context usage (`@label`, `@accessible:name`, `@info:status`, pluralized duration units), plus model-backed options (`PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`).
- **Dependencies:** QML config pages (`GlobalConfig.qml`, `ProfileConfig.qml`, dialogs/edit widgets) and C++ models; gettext plural handling is critical for duration strings.
- **Integration role:** Central translation catalog for advanced power settings UI and accessibility labels in System Settings.
- **Risks:** Some untranslated/fuzzy entries remain (e.g., `"Screen Locking"` empty; warnings around energy consumption empty). This can degrade UX consistency and accessibility messaging.
- **Study notes:** High-risk area for terminology drift because similar concepts recur many times (`Sleep`, `Standby`, `Suspend`, custom durations). Build a term map before mass updates.

## [sources/desktop/powerdevil/po/eo/plasma_applet_org.kde.plasma.battery.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/eo/plasma_applet_org.kde.plasma.battery.po)
- **Purpose:** Esperanto localization for Plasma battery applet UI (status lines, inhibition controls, power profile panel, actions/tooltips).
- **Important symbols/config:** Strings tied to `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; many accessibility and policy-oriented contexts.
- **Dependencies:** Plasma applet QML components, PowerDevil inhibition APIs, profile switching backend, and notification/action plumbing.
- **Integration role:** User-facing shell component for live battery state, sleep/screen-lock inhibition, and profile switching in panel popup.
- **Risks:** Many `#, fuzzy` markers and some empty translations (e.g., `"Allow"`, several newer inhibition-state messages). This is likely to surface as partial English in critical policy text.
- **Study notes:** Prioritize resolving fuzzy strings in `InhibitionItem.qml`; those are behavior-explaining and regulation-sensitive (explicit energy-consumption warnings).

## [sources/desktop/powerdevil/po/eo/plasma_applet_org.kde.plasma.brightness.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/eo/plasma_applet_org.kde.plasma.brightness.po)
- **Purpose:** Esperanto localization for Brightness & Color applet (display brightness, keyboard backlight/color, night light, dark mode/theme hooks).
- **Important symbols/config:** Mapped to `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`; includes dynamic placeholders (`%1%`, `%1K`, times).
- **Dependencies:** Plasma brightness controls, Night Light subsystem, theme/dark-mode toggling UI.
- **Integration role:** Provides translated quick-control and status text in brightness popup and compact representation.
- **Risks:** Untranslated strings exist (`"Dark Mode"`, `"Switch to %1"`, `"Theme"`, `"&Configure Power Management…"`), plus one fuzzy entry for `"Brightness & Color"`.
- **Study notes:** Cross-check naming consistency with battery/power applets for shared actions (`Configure…`, power management entrypoints).

## [sources/desktop/powerdevil/po/eo/plasma_runner_powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/eo/plasma_runner_powerdevil.po)
- **Purpose:** Esperanto localization for KRunner PowerDevil runner (keywords and action descriptions for suspend/hibernate/brightness commands).
- **Important symbols/config:** Keyword-sensitive entries (`"power"`, `"sleep"`, `"screen brightness "`, `"dim screen "`) and command templates with placeholders.
- **Dependencies:** `PowerDevilRunner.cpp` matching logic; localized keywords directly affect discoverability/parsing in KRunner.
- **Integration role:** Enables natural-language/keyword power commands in launcher search.
- **Risks:** Older `PO-Revision-Date` vs newer POT date suggests potential drift; keyword translation choices may reduce match quality if users type English defaults.
- **Study notes:** Validate localized keywords against runner matching behavior (whether aliases are additive vs replacement) before changing short trigger tokens.

## [sources/desktop/powerdevil/po/eo/powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/eo/powerdevil.po)
- **Purpose:** Core Esperanto localization for PowerDevil daemon/service messages, notifications, and global shortcut labels.
- **Important symbols/config:** Covers action modules (`dpms`, `handlebuttonevents`, `keyboardbrightnesscontrol`, `powerprofile`), core notifications in `powerdevilcore.cpp`, and app metadata in `powerdevilapp.cpp`.
- **Dependencies:** PowerDevil daemon internals, notification system, global shortcut framework, activity manager integration, battery device categorization.
- **Integration role:** Supplies primary runtime text for system-level power events (low/critical battery, AC plug/unplug, suspend/hibernate countdowns, shortcut names).
- **Risks:** Several `fuzzy` or inconsistent translations (example: `"Hibernate"` left untranslated once, mixed terminology for suspend/sleep/power terms). Inconsistency can confuse users in high-urgency notifications.
- **Study notes:** Build a glossary for core verbs (`sleep/suspend/hibernate/shut down`) and apply across daemon, KCM, applets, and runner to avoid cross-component semantic mismatch.

