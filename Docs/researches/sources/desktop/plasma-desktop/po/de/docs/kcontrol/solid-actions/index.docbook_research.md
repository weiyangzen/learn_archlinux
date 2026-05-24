# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/solid-actions/index.docbook

Source group: `group-012006-f788809e0a19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/solid-actions/index.docbook`

### Purpose
German DocBook user documentation for the Plasma System Settings module **“Geräte-Aktionen”** (Solid device actions). It explains how users configure actions triggered/available when new hardware devices are connected.

### Important symbols / configuration
- Document root and metadata:
  - `<article id="solid-actions" lang="&language;">`
  - Doc type: KDE DocBook XML V4.5 variant (`kdedbx45.dtd`)
  - Entities: `%German "INCLUDE"`, `%addindex "IGNORE"`
  - Release marker: `&plasma; 5.14`, date `2018-12-10`
- UI workflow sections:
  - `sect1 id="kcm_solid_actions"` main module page
  - `sect2`: intro, add action, edit action
  - `sect3 id="edit-parameter"` parameter editor details
- Key UI labels described (German):
  - Buttons: `Hinzufügen`, `Bearbeiten ...`, `Verwerfen`, `Entfernen`
  - Parameter model fields: `Parameter-Typ`, `Gerätetyp`, `Name des Wertes`
  - Match types: `Eigenschaften-Übereinstimmung`, `Inhaltliche Übereinstimmung`, `Inhaltliche Nicht-Übereinstimmung`, `Geräteschnittstellen-Übereinstimmung`
- Media dependencies:
  - Screenshots: `main.png`, `add-action.png`, `edit-action.png`

### Dependencies
- KDE DocBook toolchain and DTD/entity resolution (`dtd/kdedbx45.dtd`, shared entities like `&plasma;`, `&language;`, `&Anne-Marie.Mahfouf;`).
- Local image assets referenced by `fileref`.
- Semantic coupling to Plasma Solid device/action UI and terminology.

### Integration role
- Part of localized (`po/de`) end-user docs for `plasma-desktop`.
- Provides behavior-level guidance for KCM Solid Actions UI, including conditional logic composition in the parameter tree.
- Acts as translation-layer documentation aligned with upstream English structure and KDE docs build system.

### Risks / maintenance concerns
- **Staleness risk**: content targets Plasma 5.14; UI labels, button behavior, or condition types may have changed in later Plasma versions.
- **Localization drift**: translated strings may diverge from actual UI text if source strings changed.
- **Logic wording ambiguity**: “Inhaltliche Nicht-Übereinstimmung” description (“irgendeine untergeordnete Eigenschaft muss wahr sein”) may be semantically surprising vs expected negation semantics; worth verification against implementation/UI behavior.
- **Asset coupling**: missing/renamed PNGs will break rendered screenshot sections.

### Study notes
- This file is documentation-only (no executable logic), but it encodes the conceptual model of Solid action matching:
  - top-level condition must evaluate true,
  - nested condition tree determines action visibility,
  - parameter type controls evaluation semantics.
- For source research, pair this with:
  - KCM implementation of Solid Actions (to validate condition semantics),
  - current Plasma docs/version to detect drift from 5.14 language and workflow.

