# Research: sources/desktop/powerdevil/po/ne/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013292-3fedbbb681a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/powerdevil/po/ne/plasma_applet_org.kde.plasma.battery.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/ne/plasma_applet_org.kde.plasma.battery.po)

**Purpose**
- Nepali (`Language: ne`) gettext catalog for KDE Plasma Power & Battery applet UI text.
- Maps source strings from `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, and `main.qml` into localized output.

**Important symbols / configuration**
- Header metadata shows very old translation state: `PO-Revision-Date: 2007-10-20`, `Last-Translator: Automatically generated`, while template date is `2026-05-22`.
- `Plural-Forms: nplurals=2; plural=n !=1` controls `msgid_plural` selection.
- Many entries are untranslated (`msgstr ""`), and several are marked `#, fuzzy` (low-confidence carryovers).
- Contains contextual keys via `msgctxt` (accessibility labels, tooltip variants, power-profile context) that must be preserved exactly.
- Includes obsolete strings (`#~`) from older battery monitor UI, useful for historical drift analysis.

**Dependencies**
- GNU gettext PO tooling and KDE i18n extraction/merge pipeline.
- Runtime consumers are QML components in the PowerDevil/Plasma battery applet.
- Formatting placeholders `%1`, `%2`, and `%1%` depend on correct positional preservation in translation.

**Integration role**
- Provides user-facing language layer for battery state, charge time, inhibition controls, and power profile behavior/messages.
- Affects accessibility/compliance text (explicit energy-consumption notices), so localization quality impacts both UX and regulatory messaging clarity.

**Risks**
- High localization incompleteness: large untranslated surface means fallback to source language in Nepali locale.
- Fuzzy legacy mappings (e.g., “Not present” tied to old “Plugged in”) suggest semantic mistranslation risk.
- Placeholder/context mistakes could break message clarity or runtime formatting in dynamic status strings.
- Obsolete `#~` entries may confuse maintainers if not periodically pruned.

**Study notes**
- Prioritize auditing `fuzzy` and empty `msgstr` entries tied to safety/compliance and status-critical messages.
- Verify plural handling for Nepali against current KDE localization standards.
- Cross-check context-heavy strings (`msgctxt`) and accessibility text first; these are easiest to regress during bulk translation updates.

