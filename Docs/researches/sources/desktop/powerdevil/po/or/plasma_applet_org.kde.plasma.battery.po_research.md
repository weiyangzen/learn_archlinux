# Research: sources/desktop/powerdevil/po/or/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013297-0f7087c3d944`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/or/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Oriya (`or`) localization catalog for the Plasma “Power & Battery” applet UI (battery state, charging text, inhibition controls, power profiles).
- **Important symbols/config:** Standard PO header (`Language: or`, `Plural-Forms: nplurals=2; plural=(n!=1);`), many `msgctxt` entries for disambiguation, `%1` placeholders and `%1%` formatted percentages, pluralized entries via `msgid_plural`/`msgstr[0|1]`.
- **Dependencies:** Strings are sourced from QML components referenced in comments (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`), and rendered through KDE i18n (`kde-format`, one `kde-kuit-format` message with `<nl/>`/`<command>` markup).
- **Integration role:** Provides runtime translations for applet labels/tooltips/accessibility text, including policy/compliance messaging (energy-consumption warning), power-profile status, and app inhibition actions (`Allow`/`Unblock`).
- **Risks:** `msgstr` entries are currently empty, so Oriya users will likely see fallback English; placeholder/context errors would break clarity (`%1`, `%2`, accessibility-specific text); “minimize length” strings risk truncation or poor UX if translated too long.
- **Study notes:** Prioritize correctness for accessibility and control-flow strings (blocking sleep/locking), preserve KUIT tags and placeholders exactly, and verify plural behavior for app-count notifications.

### `sources/desktop/powerdevil/po/or/plasma_runner_powerdevil.po`
- **Purpose:** Oriya localization for the PowerDevil KRunner plugin (power actions + brightness command parsing/help text).
- **Important symbols/config:** Keyword-driven entries (`power`, `suspend`, `hibernate`, `hybrid sleep`, `screen brightness `, `dim screen `), including context notes about required trailing spaces and placeholder position (`screen brightness <percent value>`).
- **Dependencies:** Backed by `PowerDevilRunner.cpp` strings; depends on KRunner keyword matching behavior and KDE translation extraction (`kde-format`, one `no-c-format` help text).
- **Integration role:** Localized keywords/descriptions directly affect discoverability and command invocation from KRunner; action labels map to suspend/hibernate/hybrid sleep and brightness adjustments.
- **Risks:** Empty `msgstr` means no Oriya localization; incorrect translation of command keywords/trailing spaces can break matching semantics; `%1%` output string must preserve numeric insertion.
- **Study notes:** Treat keyword entries as functional tokens, not only UI prose; validate that translated commands remain practical for typing and still match parser expectations.

### `sources/desktop/powerdevil/po/or/powerdevil.po`
- **Purpose:** Core Oriya localization catalog for PowerDevil daemon/system notifications/global shortcut names.
- **Important symbols/config:** Header includes `Plural-Forms: nplurals=2; plural=(n!=1);`; contains translator metadata placeholders, extensive `msgctxt` for action semantics, and many `%1`/`%2` substitutions (battery percentages, vendor/product names, device names).
- **Dependencies:** Strings originate from C++ core and action modules (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `powerdevilscreenbrightnessagent.cpp`, bundled actions like `dpms.cpp`, `powerprofile.cpp`).
- **Integration role:** Supplies localized system-level UX: low/critical battery warnings, shutdown/hibernate/sleep countdown prompts, AC/battery transition notices, brightness and power-profile global shortcut names.
- **Risks:** Empty translations reduce locale coverage for critical alerts; malformed placeholders or quote characters in device messages could degrade notification readability; action-context mistranslation could mislead high-impact operations (`Shut Down Now`, `Hibernate Now`, `Sleep Now`).
- **Study notes:** High-priority translation set should include safety-critical notifications and global shortcut labels first; ensure consistency between applet and daemon terminology (“Sleep”, “Suspend”, “Power Save”, “Balanced”, “Performance”).

