# Research: sources/desktop/powerdevil/po/hne/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013266-b2fcb5ff1ea4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/hne/plasma_applet_org.kde.plasma.battery.po`

**Purpose**
- Gettext PO catalog for KDE Plasma Power/Battery applet strings, targeting locale `hne`.
- Provides localized UI text for battery state, power profiles, sleep/screen-lock inhibition, accessibility labels, and related errors/tooltips.

**Important Symbols / Configuration**
- Header metadata:
  - `Language: hne`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
  - `POT-Creation-Date: 2026-05-22`
  - Very old `PO-Revision-Date: 2009-01-28`
- Core PO constructs used:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation
  - `msgid_plural` + plural `msgstr[0..]`
  - `#, fuzzy` markers (needs translator review)
  - `#~` obsolete/deprecated entries kept as history
- Placeholder and formatting-sensitive strings:
  - `%1`, `%2` substitutions
  - KUIT/markup-like content (`<nl/>`, `<command>...</command>`)
  - Accelerator markers (`&Show...`, `&Configure...`)
  - Accessibility-context strings (`accessible-only status text`, EU regulation note)

**Dependencies**
- KDE/Qt i18n pipeline (gettext PO workflow, `kde-format`/`kde-kuit-format` expectations).
- Source QML files referenced in comments (e.g., `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) consume these keys at runtime.

**Integration Role**
- Locale resource file loaded by Plasma/PowerDevil translation system.
- Affects end-user wording in applet UI, status line, tooltip/action text, and accessibility narration for power/sleep behavior and profile management.

**Risks**
- Large number of empty `msgstr` entries means fallback to source language (likely English), causing mixed-language UX.
- Many `fuzzy` entries may carry semantically wrong legacy translations.
- Outdated catalog vs new POT (2026) suggests missing newer features/wording (power profiles, inhibition flows, thermal/lap detection messages).
- Placeholder/markup mistakes in translation could break rendered text or produce incorrect runtime interpolation.
- Locale identity risk: file comment says Hindi translation while `Language` is `hne`; possible linguistic mismatch for target users.

**Study Notes**
- Prioritize review of:
  - `fuzzy` entries
  - empty `msgstr`
  - plural entries and `%` placeholders
  - accessibility/EU energy-consumption warning strings
- Validate with gettext tooling (`msgfmt --check`) and KDE localization QA to catch format/placeholder/context issues.
- Cross-check removed `#~` legacy battery/brightness strings to understand historical scope changes and avoid reintroducing obsolete terminology.

