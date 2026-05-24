# Research: sources/desktop/powerdevil/po/as/powerdevil.po

Source group: `group-013231-fe15a0944799`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/as/powerdevil.po`

### Purpose
Assamese (`as`) gettext catalog for KDE PowerDevil UI strings. It localizes runtime/user-facing text for power actions, battery alerts, brightness shortcuts, app metadata, and notifications.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: powerdevil`
  - `POT-Creation-Date: 2026-04-28`
  - Very old `PO-Revision-Date: 2009-01-15` (stale translation timeline)
  - `Language: as`, `Plural-Forms: nplurals=2; plural=n != 1;`
- Contextual localization keys:
  - `msgctxt` used heavily (e.g., shortcut menu labels, display labels, credit fields).
  - Format marker `#, kde-format` indicates KDE/i18n formatting expectations.
- Status markers:
  - Many untranslated entries (`msgstr ""`).
  - Multiple `#, fuzzy` entries (potentially outdated/inexact translations).
  - Large set of obsolete entries prefixed with `#~` (legacy strings retained for history).

### Dependencies
- Depends on GNU gettext PO tooling and KDE localization pipeline (Lokalize noted via `X-Generator`).
- String extraction ties to source references in comments, e.g.:
  - `actions/bundled/*.cpp`
  - `controllers/*.cpp`
  - `powerdevilcore.cpp`, `powerdevilapp.cpp`, `powerdevilscreenbrightnessagent.cpp`
- Depends on stable source `msgid`/`msgctxt`; upstream string changes invalidate/fuzzify translations.

### Integration role
This file is the Assamese localization unit consumed during build/runtime message lookup for PowerDevil. It maps canonical English `msgid` + context to Assamese output in KDE UI surfaces (menus, notifications, power-state prompts).

### Risks
- High untranslated coverage means Assamese users likely see fallback English for many critical power messages.
- `fuzzy` translations may be semantically wrong for safety-relevant actions (`Shut Down Now`, sleep/hibernate prompts).
- Stale revision date suggests long-term drift from current PowerDevil terminology/features.
- Obsolete (`#~`) entries can complicate maintenance review if not periodically cleaned.

### Study notes
- Prioritize translation completion for high-impact runtime alerts and action buttons (battery critical, shutdown/hibernate countdown, AC plug/unplug events).
- Review all `fuzzy` entries against current `msgid` meaning and `msgctxt`.
- Validate placeholder handling (`%1`, `%2`, `%1%`) and quote style in Assamese strings to prevent runtime formatting issues.
- Compare against newer/complete locales to accelerate consistent terminology for power profile and brightness controls.

