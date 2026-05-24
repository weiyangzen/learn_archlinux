# Research: sources/desktop/powerdevil/po/ta/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013319-f41ef54c5c95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/ta/kcm_mobile_power.po`
- **Purpose:** Tamil localization for the mobile-oriented Power KCM (`plasma-settings`) covering battery info, device types, charge state, timeout presets, and power profile labels.
- **Important symbols/config:** PO header shows `Language: ta`, `Plural-Forms: nplurals=2; plural=n != 1;`; many `msgctxt` entries for UI semantics; one `#, fuzzy` entry at `mobilepower.cpp:40`.
- **Dependencies:** Strings are consumed by `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML files like `ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`.
- **Integration role:** Provides localized text for mobile battery/settings UI and profile selection flow.
- **Risks:** File is stale (`PO-Revision-Date: 2021-10-31` vs `POT-Creation-Date: 2026-03-08`), many untranslated `msgstr ""`, and a likely incorrect fuzzy translation (`"30 min"` mapped to `"10 நிமி"`).
- **Study notes:** Prioritize clearing fuzzy/untranslated entries; align power-profile terminology with other Tamil PowerDevil PO files.

### `sources/desktop/powerdevil/po/ta/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Tamil localization for advanced PowerDevil profile configuration KCM (AC/battery/low-battery profiles, suspend behavior, brightness rules, script hooks, charge thresholds).
- **Important symbols/config:** Extensive use of `msgctxt` for accessibility (`@accessible:name`), UI role labels, and pluralized duration units (`second/minute/.../year`).
- **Dependencies:** Backs UI/model sources like `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, and QML pages (`GlobalConfig.qml`, `ProfileConfig.qml`, etc.).
- **Integration role:** Core translation layer for detailed desktop power policy editing.
- **Risks:** Long strings in controls marked with “caution: watch for string length” may overflow; accelerator markers (`&`) must stay unique/valid; semantic consistency needed for similar actions (sleep/standby/hibernate).
- **Study notes:** Translation coverage is high and recent (`2025-11-30`); review only for new POT drift and UI-fit regressions.

### `sources/desktop/powerdevil/po/ta/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Tamil localization for Plasma battery applet UI (battery states, remaining time, inhibition controls, power-profile status/errors).
- **Important symbols/config:** Heavy contextualization around inhibition semantics and accessibility-only status text; plural handling for application-count messages.
- **Dependencies:** Used by QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and integrates concepts from power profile backends (`TLP`, `power-profiles-daemon` messaging).
- **Integration role:** User-facing tray/app popup strings for runtime power status and controls.
- **Risks:** Messaging is behavior-critical (manual sleep/lock blocking warnings, thermal/performance constraints); mistranslation can cause wrong user decisions. Large legacy obsolete block increases maintenance noise.
- **Study notes:** Fairly current (`PO-Revision-Date: 2026-01-31`); validate nuanced strings around “block/unblock/allow” and profile-request reasons.

### `sources/desktop/powerdevil/po/ta/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Tamil localization for Brightness & Color applet (screen/keyboard brightness, dark mode toggle, Night Light phase/status/scheduling).
- **Important symbols/config:** Context-sensitive labels (`Backlight on or off`, phase/status distinctions), temperature placeholder `%1K`, and scheduled-time placeholders `%1`.
- **Dependencies:** QML files `BrightnessItem.qml`, `DarkModeItem.qml`, `NightLightItem.qml`, `PopupDialog.qml`, `main.qml`.
- **Integration role:** Localized control/status surface for display color and brightness quick settings.
- **Risks:** Time/phase wording must remain precise (scheduled vs active transitions); short labels (“On/Off/Low/High”) can be ambiguous if context is lost.
- **Study notes:** Good coverage and recent revision; focus review on Night Light state-machine wording consistency.

### `sources/desktop/powerdevil/po/ta/plasma_runner_powerdevil.po`
- **Purpose:** Tamil localization for PowerDevil KRunner plugin keywords and action descriptions (sleep/hibernate/hybrid sleep and brightness commands).
- **Important symbols/config:** Keyword strings are functional triggers; special entries require exact formatting (e.g., trailing space in `"screen brightness "` / `"dim screen "`, placeholder `<percent value>`).
- **Dependencies:** Bound to `PowerDevilRunner.cpp` command parsing and result text.
- **Integration role:** Enables power-management command discovery/execution via KRunner in Tamil.
- **Risks:** Older translation (`2023-09-10`) vs POT (`2025-11-17`) suggests potential drift; keyword translation choices may impact discoverability and parser behavior if formatting changes.
- **Study notes:** Treat keyword entries as interface contracts; verify parser expectations before editing localized trigger terms.

### `sources/desktop/powerdevil/po/ta/powerdevil.po`
- **Purpose:** Main Tamil localization for the PowerDevil daemon and shared power-management actions (shortcuts, notifications, low/critical battery flows, AC/battery transitions).
- **Important symbols/config:** Covers many runtime-critical messages from core/action/controller C++ sources; includes action button labels for emergency flows (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
- **Dependencies:** Referenced across `actions/bundled/*`, `controllers/*`, `powerdevilcore.cpp`, `powerdevilapp.cpp`, `powerdevilscreenbrightnessagent.cpp`.
- **Integration role:** Primary localization for system power daemon UX and notifications across Plasma.
- **Risks:** Safety/urgency messaging quality is high-impact (critical battery countdowns, power warnings). Placeholder integrity (`%1`, `%2`) and semantic accuracy are essential.
- **Study notes:** Very current (`PO-Revision-Date: 2026-05-02`); prioritize regression checks on critical notification/action strings and shortcut naming consistency.

