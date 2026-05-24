# Research: sources/desktop/powerdevil/po/hsb/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013268-dbe85f9cfd44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/powerdevil/po/hsb/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Upper Sorbian localization catalog for the Plasma battery/power applet UI (battery state, inhibition controls, power profiles, tooltips, and menu actions).
- **Important symbols/configuration**:
  - Header metadata: `Language: hsb`, `Plural-Forms: nplurals=4 ...`.
  - Source mappings to QML: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.
  - Heavy use of `%1` placeholders, `msgctxt`, and accessibility/UX-specific contexts (including explicit EU energy-consumption wording).
  - Contains many `#, fuzzy` and empty `msgstr` entries; also many obsolete `#~` historical strings.
- **Dependencies**:
  - KDE i18n/gettext pipeline (`kde-format`, `kde-kuit-format`).
  - Runtime strings consumed by Plasma Power/Battery applet QML components.
- **Integration role**: Provides localized labels/messages for charging state, sleep/screen-lock inhibition, profile switching, and contextual warnings in the applet and tooltip/status text.
- **Risks**:
  - Very old `PO-Revision-Date` (2008) vs recent POT (2026) strongly suggests translation drift.
  - Untranslated/fuzzy critical UX strings may fall back to English.
  - Placeholder/context mistakes (`%1`, role-specific `msgctxt`) can break meaning or produce awkward UI text.
  - Some strings explicitly request short/minimal wording; overflow risk if translated verbosely.
- **Study notes**:
  - Prioritize fuzzy/empty entries tied to safety/power behavior and accessibility.
  - Preserve context exactly for near-duplicate inhibition strings.
  - Validate plural-sensitive and placeholder strings in UI, not only syntactically.

---

### FILE: `sources/desktop/powerdevil/po/hsb/plasma_runner_powerdevil.po`

- **Purpose**: Upper Sorbian localization for the PowerDevil KRunner plugin (power-action discovery keywords and brightness commands).
- **Important symbols/configuration**:
  - Keyword strings in `PowerDevilRunner.cpp` such as `power`, `suspend`, `sleep`, `hibernate`, `hybrid sleep`, `screen brightness`.
  - Special keyword forms with required trailing space (e.g., `screen brightness `, `dim screen `).
  - Placeholder-based keyword/help text: `screen brightness <percent value>`, `Set Brightness to %1%`.
  - Mix of translated, fuzzy, and empty entries; obsolete legacy power-profile/governor keywords in `#~`.
- **Dependencies**:
  - KRunner query matching behavior.
  - PowerDevil runner command parsing and action execution.
- **Integration role**: Defines localized trigger vocabulary and action descriptions that users type into KRunner to suspend/hibernate or adjust brightness.
- **Risks**:
  - Translating keywords incorrectly can reduce discoverability or break expected command matching.
  - Losing required trailing spaces/context markers can change parser behavior.
  - Missing translations for newer terms (`hybrid sleep`, `power`) create inconsistent command UX.
- **Study notes**:
  - Treat keyword entries as functional tokens, not just prose.
  - Verify `%1` and `<...>` placeholder semantics remain intact.
  - Test localized commands interactively after updates.

---

### FILE: `sources/desktop/powerdevil/po/hsb/powerdevil.po`

- **Purpose**: Main Upper Sorbian translation catalog for PowerDevil daemon/core components (shortcuts, notifications, battery alerts, power-source events, and action prompts).
- **Important symbols/configuration**:
  - Header includes `Plural-Forms` and translator metadata.
  - Wide source coverage: bundled actions, controllers, `powerdevilcore.cpp`, app metadata, brightness agent.
  - High-impact user-facing strings: low/critical battery notifications, 60-second shutdown/hibernate/sleep timers, immediate action buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`), power-cord plug/unplug states.
  - Numerous fuzzy/untranslated strings and many obsolete historical entries.
- **Dependencies**:
  - KDE translation framework and notification/action subsystems.
  - PowerDevil runtime modules (shortcut registration, power profile handling, battery/device monitoring).
- **Integration role**: Supplies localized text for daemon identity, global shortcut labels, and urgent system power-state messaging.
- **Risks**:
  - Stale translation base (`PO-Revision-Date` 2008, POT 2026) increases mismatch risk.
  - Emergency prompts and policy messages must be precise; poor translation can cause incorrect user decisions.
  - Placeholder/context issues (`%1`, vendor/product composition) can degrade clarity.
- **Study notes**:
  - Prioritize correctness for critical alert/action strings first.
  - Review fuzzy translations around new terminology (`Power Cord`, `Switch Power Profile`, 1% brightness step actions).
  - Keep obsolete `#~` entries as history only; avoid reusing without checking current source contexts.

