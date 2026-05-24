# Research: sources/desktop/powerdevil/po/zh_CN/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013331-a4f0a7a82bde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/powerdevil/po/zh_CN/kcm_mobile_power.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/zh_CN/kcm_mobile_power.po)
- **Purpose:** Simplified Chinese localization for the mobile-focused PowerDevil KCM UI (battery info, device list, screen timeout, suspend timing, power profile labels).
- **Important symbols/config:** `msgctxt` is used for disambiguation (notably power profile combobox labels and formatted `%1` strings); fixed timeout presets (`30 sec` … `Never`); `Plural-Forms: nplurals=1; plural=0`.
- **Dependencies:** Bound to source keys from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML pages (`BatteryPage.qml`, `Graph.qml`, `main.qml`) via KDE i18n extraction.
- **Integration role:** Supplies runtime strings for the mobile power settings panel and battery detail views; affects user-facing status wording and option labels.
- **Risks:** Placeholder fidelity (`%1`, `%1%`) and context-sensitive strings must remain exact; mistranslation could confuse power actions; “Never/从不” semantics are policy-critical.
- **Study notes:** Cross-check with upstream QML layout for string length pressure and ensure charge-state/device-type enumerations stay synchronized with backend enums.

### [sources/desktop/powerdevil/po/zh_CN/kcm_powerdevilprofilesconfig.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/zh_CN/kcm_powerdevilprofilesconfig.po)
- **Purpose:** zh_CN localization for the main Power Management KCM profile/config screens (AC/Battery/Low Battery profiles, suspend/display behavior, battery thresholds, automation hooks).
- **Important symbols/config:** Extensive accelerator markers (`&`), accessibility contexts (`@accessible:name`), pluralized duration units, and status/warning copy for unsupported actions and energy impact.
- **Dependencies:** Strings map to C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`) and multiple QML forms/dialogs (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role:** Provides all user-visible text for policy authoring, threshold tuning, and scripted hooks in the desktop KCM flow.
- **Risks:** High risk of placeholder/accelerator regressions; incorrect unit/plural rendering impacts duration UX; “unsupported action” warnings must stay precise to avoid unsafe configs.
- **Study notes:** Validate consistency between profile pages and battery applet vocabulary (Sleep/Standby/Hibernate, profile names) and confirm shortcut mnemonics don’t collide excessively in zh_CN.

### [sources/desktop/powerdevil/po/zh_CN/plasma_applet_org.kde.plasma.battery.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/zh_CN/plasma_applet_org.kde.plasma.battery.po)
- **Purpose:** zh_CN localization for Plasma’s battery/power tray applet, including battery state, time estimates, inhibition controls, and power profile interaction.
- **Important symbols/config:** Rich `msgctxt` usage for accessibility-only text and inhibition reason templates; plural messages for app request counts; policy/regulatory warning text about higher energy consumption.
- **Dependencies:** Connected to QML applet components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`, compact representation views).
- **Integration role:** Drives live status text, menu actions, and explanatory notices in the system tray power UI.
- **Risks:** Incorrect `%1/%2` substitution or plural handling can invert meaning of app-blocking state; accessibility strings must remain semantically complete; concise-warning strings have length constraints.
- **Study notes:** Prioritize testing inhibition state matrix (manual block vs app block vs allow/unblock) and profile-availability messages (`TLP`, `power-profiles-daemon`) for clarity.

### [sources/desktop/powerdevil/po/zh_CN/plasma_applet_org.kde.plasma.brightness.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/zh_CN/plasma_applet_org.kde.plasma.brightness.po)
- **Purpose:** zh_CN localization for the Brightness & Color applet (display/keyboard brightness, Night Light, dark mode/theme controls).
- **Important symbols/config:** State labels (Off/Low/Medium/High/On), `%1%` and `%1K` placeholders, transition schedule phrases for day/night phases.
- **Dependencies:** QML-driven applet pieces (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`).
- **Integration role:** Provides status narration and action labels for quick settings in tray popup and icon tooltips.
- **Risks:** Temporal status wording is easy to mistrender (scheduled vs in-progress transitions); placeholder format errors break readability; “suspended” vs “not enabled/not running” distinctions are operationally important.
- **Study notes:** Verify translation consistency across color-related terms (“Night Light”, “night color temperature”) and check command phrases tied to middle-click/scroll affordances.

### [sources/desktop/powerdevil/po/zh_CN/plasma_runner_powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/zh_CN/plasma_runner_powerdevil.po)
- **Purpose:** zh_CN localization for the PowerDevil KRunner plugin (query keywords plus action/result text for suspend and brightness commands).
- **Important symbols/config:** Keyword entries with strict formatting constraints, including required trailing spaces (`"screen brightness "` / `"dim screen "`), placeholder command pattern (`<percent value>`), and `%1%` output text.
- **Dependencies:** Mapped to `PowerDevilRunner.cpp` command parsing and action generation.
- **Integration role:** Determines discoverability and correctness of localized runner queries and action descriptions in KRunner.
- **Risks:** Any keyword drift or missing trailing space can break query matching; translated command syntax must stay compatible with parser expectations.
- **Study notes:** Treat these strings as semi-API tokens; validate localized keywords against actual parser behavior before adjusting phrasing.

### [sources/desktop/powerdevil/po/zh_CN/powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/zh_CN/powerdevil.po)
- **Purpose:** Core zh_CN localization for the PowerDevil daemon/service: notifications, warnings, global shortcuts, battery events, and app metadata/credits.
- **Important symbols/config:** Many policy-critical notifications (low/critical battery, countdown actions, AC/battery transitions), shortcut labels, and `%1/%2` device placeholders.
- **Dependencies:** References broad backend modules (`powerdevilcore.cpp`, bundled actions, brightness agents, controllers, app entrypoint).
- **Integration role:** Feeds system notifications, shortcut UI labels, and daemon identity strings used across Plasma power workflows.
- **Risks:** Safety-impacting copy must be exact (critical battery countdown, “Shut Down Now/Hibernate Now/Sleep Now”); placeholder mistakes can misidentify devices or percentages.
- **Study notes:** Compare terminology consistency with KCM/applet PO files (Sleep vs Suspend, Power Profile naming) and verify notification tone/action clarity under low-power edge cases.

