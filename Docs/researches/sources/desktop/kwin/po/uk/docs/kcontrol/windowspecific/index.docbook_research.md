# Research: sources/desktop/kwin/po/uk/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011217-cc29adbf1678`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/uk/docs/kcontrol/windowspecific/index.docbook`

### Purpose
Ukrainian DocBook manual page for KDE/KWin “Window Rules” (`Правила вікон`), explaining how users define per-window matching criteria and enforced attributes in KWin, including walkthroughs and workaround recipes for app-specific behavior bugs.

### Important symbols and configuration
- Root metadata:
  - `<book id="windowspecific" lang="&language;">`
  - DTD: `kdedbx45.dtd` with locale entity `% Ukrainian "INCLUDE"`.
  - Version markers: date `23 червня 2016 року`, release `Плазма 5.8`.
- Structural anchors (`id`/`linkend`) form internal navigation and cross-references:
  - Core chapters: `window-specific`, `overview`, `kwin-rule-editor`, `window-matching0`, `window-attributes1`, `examples`, `application-workarounds`, `credits`.
  - Key subsections: `rule-evaluation`, `parameters`, `attributes`, and multiple scenario IDs (Kopete, Thunderbird, Emacs).
- UI/action vocabulary documented for rule lifecycle:
  - Create/edit/delete/import/export/reorder rules.
  - Rule ordering semantics: first matching rule value wins for conflicting attributes.
- Rule model documented in detail:
  - Matching fields: window class/role/type/title/host, with operators (ignore, exact, substring, regex).
  - Attribute policy modes: “Do Not Affect”, “Apply Initially”, “Remember”, “Force”, “Apply Now”, “Force Temporarily”.
  - Attribute groups: size/position, arrangement/access, appearance/fixes.

### Dependencies
- Doc toolchain dependencies:
  - KDE DocBook variant (`-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`).
  - Shared entities/macros such as `&kwin;`, `&kde;`, `&FDLNotice;`, `&documentation.index;`.
- Asset dependencies:
  - Many referenced screenshots/icons via `<imagedata fileref="...png">` (must exist in doc asset set).
- External references:
  - KDE UserBase page history and KWin Rules page.
  - Qt regex docs (`qregexp.html`), KDE bug report URL.

### Integration role
Serves as localized end-user documentation within the KWin/KControl docs tree (`po/uk`), likely consumed by KDE documentation build and help viewers (KHelpCenter/System Settings help), with tight coupling to UI labels and rule editor workflow.

### Risks and maintenance concerns
- Staleness risk:
  - Release text is Plasma 5.8-era; some UI labels/paths/options may differ in newer Plasma/KWin.
  - Regex doc points to Qt5 `QRegExp`, which may be outdated relative to newer Qt APIs.
- Localization consistency risk:
  - Heavy UI-string embedding means drift if upstream UI wording changes.
- Build/render risk:
  - Missing/renamed `fileref` PNG assets or broken `linkend` IDs would degrade output quality.
- Content complexity risk:
  - Rule-priority and force/temporary semantics are subtle; translation ambiguity can cause user misconfiguration.

### Study notes
- If researching behavior semantics, prioritize these sections:
  - `rule-evaluation` (precedence/conflict resolution),
  - `parameters` (attribute application policy),
  - `window-matching0` + `attributes` (matching/override model).
- Example chapters provide practical test cases for validating understanding:
  - Akregator fixed desktop/geometry,
  - Kopete multi-rule precedence,
  - Thunderbird multi-window-role handling,
  - Emacs/gVim workaround via size-constraint override.


