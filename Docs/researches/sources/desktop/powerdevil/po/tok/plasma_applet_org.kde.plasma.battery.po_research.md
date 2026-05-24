# Research: sources/desktop/powerdevil/po/tok/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013323-f13e5a535fa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/tok/plasma_applet_org.kde.plasma.battery.po`

**Purpose**
- Toki Pona (`Language: tok`) gettext catalog for the Plasma Power & Battery applet UI (QML sources like `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- Localizes battery status, sleep/screen-lock inhibition controls, and power profile messaging.

**Important symbols / configuration**
- Header metadata: `Project-Id-Version: plasma-workspace`, `POT-Creation-Date: 2026-05-22`.
- Plural rule is explicitly set: `nplurals=4; plural=n == 0 ? 0 : n == 1 ? 1 : n == 2 ? 2 : 3;`.
- Uses many `msgctxt` entries for disambiguation (accessibility text, button action semantics, power profile context).
- `%1` placeholders are heavily used for percentages, time, app name/reason, and mode names.

**Dependencies**
- Runtime depends on KDE i18n/gettext loading this `.po` (compiled to `.mo` in build/packaging flow).
- String keys are coupled to QML/C++ callsites in PowerDevil/Plasma applet source.

**Integration role**
- User-facing localization layer for battery tray applet behavior and notifications.
- Covers regulatory/accessibility-relevant wording (explicit energy-consumption warning text and accessible variants).

**Risks**
- All `msgstr` entries are empty: current state is untranslated/fallback-to-source.
- Placeholder or plural-form mistakes would cause broken UI text or grammar regressions.
- Context-sensitive strings (`msgctxt`) must stay aligned with source intent; mistranslation could invert behavior (“Allow” vs “Unblock”).

**Study notes**
- Prioritize translating safety/behavior-critical strings first: inhibition toggles, failure messages, profile activation errors.
- Verify `%1` ordering and punctuation for Toki Pona output.
- Test in UI for truncation (notably “minimize length” laptop-lid/external-monitor warning).


## FILE: `sources/desktop/powerdevil/po/tok/plasma_runner_powerdevil.po`

**Purpose**
- Toki Pona localization catalog for the PowerDevil KRunner plugin (`PowerDevilRunner.cpp`).
- Covers command keywords and action descriptions for suspend/hibernate/hybrid sleep and brightness control.

**Important symbols / configuration**
- Header metadata: `POT-Creation-Date: 2025-11-17`.
- Keyword entries include strict translator notes (e.g., must end with space: `"screen brightness "` / `"dim screen "`; placeholder-at-end rules).
- Contains `%1%` substitution (`Set Brightness to %1%`), and no-c-format note on one descriptive string.

**Dependencies**
- Coupled to KRunner query parsing behavior in `PowerDevilRunner.cpp`.
- Depends on KDE i18n lookup for command aliases and result labels.

**Integration role**
- Affects discoverability and command matching in launcher search.
- Localization here is functional, not only cosmetic: translated keywords can influence what users can type.

**Risks**
- Empty `msgstr` means no localized commands yet.
- Incorrect translation of keyword tokens or trailing-space constraints can break parser matching.
- Ambiguous translation of sleep/hibernate terms can cause user-action mistakes.

**Study notes**
- Treat keyword strings as interface contracts; keep parser-sensitive formatting exactly as annotated.
- Validate translated commands interactively in KRunner (query matching + action execution).
- Keep action labels and descriptions semantically aligned with actual power operations (RAM vs disk vs hybrid).

