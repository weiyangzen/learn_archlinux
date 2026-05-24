# Research: sources/desktop/powerdevil/po/ku/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013282-ee8253e58146`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/ku/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Kurdish (`ku`) localization catalog for the Plasma battery applet UI (`Power & Battery`), covering battery state text, inhibition controls, power profile messaging, and tooltip/status strings.
- **Important symbols/configuration:** Header shows `POT-Creation-Date: 2026-05-22` but `PO-Revision-Date: 2008-12-26`; `Plural-Forms: nplurals=2; plural=(n != 1);`; many entries are `fuzzy` and many `msgstr` are empty. Heavily uses `msgctxt` (accessibility text, button semantics, profile context), placeholders (`%1`, `%1%`), and KUIT markup (`<nl/>`, `<command>`).
- **Dependencies:** Bound to strings extracted from QML files (`BatteryItem.qml`, `InhibitionItem.qml`, `main.qml`, `PowerProfileItem.qml`) and KDE gettext tooling (`kde-format`, `kde-kuit-format`).
- **Integration role:** Provides localized runtime labels for tray/applet battery UX, inactivity inhibition policy controls, and power-profile state explanations, including regulatory/accessibility wording.
- **Risks:** Large untranslated/fuzzy surface means mixed-language UI in Kurdish; semantic mismatches on sensitive strings (sleep/locking, “Allow/Unblock”, performance thermal warnings) can mislead user actions; placeholder/markup mistakes would break rendered text quality.
- **Study notes:** Prioritize fuzzy+empty entries in active applet paths; validate consistency between short status labels and longer accessible-only variants; verify plural/placeholder handling in profile-request strings.

## FILE: `sources/desktop/powerdevil/po/ku/plasma_runner_powerdevil.po`

- **Purpose:** Kurdish localization for the PowerDevil KRunner plugin strings and command keywords (suspend/hibernate/hybrid sleep, brightness commands).
- **Important symbols/configuration:** `POT-Creation-Date: 2025-11-17`, `PO-Revision-Date: 2009-01-08`; many keyword strings and action descriptions are untranslated/fuzzy. Critical keyword contexts include trailing-space requirements (`"screen brightness "`, `"dim screen "`) and placeholder pattern (`"screen brightness <percent value>"`).
- **Dependencies:** Maps directly to `PowerDevilRunner.cpp` strings; consumed by KRunner matching/label rendering and action invocation text.
- **Integration role:** Controls discoverability and usability of power commands in launcher/search workflows; localized keywords can affect whether users can trigger actions naturally in Kurdish.
- **Risks:** Untranslated or poorly translated keywords reduce match hit rate; losing required trailing space/placeholder semantics can break parser expectations; fuzzy carryover from older keyword schemes may cause inconsistent command guidance.
- **Study notes:** Treat keyword entries as behavior-affecting, not just cosmetic; check exact spacing/pattern constraints; confirm terminology consistency with applet/daemon terms for Sleep/Hibernate/Power Save.

## FILE: `sources/desktop/powerdevil/po/ku/powerdevil.po`

- **Purpose:** Main Kurdish localization catalog for the PowerDevil daemon/system component, including notifications, global shortcut names, battery alerts, AC/battery transition notices, and app metadata/credits.
- **Important symbols/configuration:** `POT-Creation-Date: 2026-04-28`, `PO-Revision-Date: 2008-12-31`; many modern strings empty/fuzzy. Key domains include global shortcut labels (`Turn Off Screen`, `Suspend`, brightness controls), critical battery countdown actions (`Shut Down Now`, `Hibernate Now`, `Sleep Now`), and device-type battery warnings.
- **Dependencies:** Sourced from multiple C++ units (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*.cpp`, brightness controllers/agents). Uses KDE context tagging extensively (`@action:button`, `@action:inmenu`, `@info:credit`).
- **Integration role:** Supplies user-facing system notifications and action labels across core power-management behavior, shortcut registration, and policy feedback.
- **Risks:** Stale translation base can cause mixed-language critical alerts during low-battery events; mistranslation in shutdown/suspend countdown flows has high UX/safety impact; inconsistent legacy terminology in obsolete entries can confuse maintainers during updates.
- **Study notes:** Prioritize translation quality for high-stakes battery-critical and shutdown/sleep strings; verify shortcut names remain concise and distinct; separate active strings from large obsolete history block to reduce maintenance noise.

