# Research: sources/desktop/kwin/po/ca/docs/kcontrol/windowspecific/index.docbook

Source group: `group-010973-cd801f41c463`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/kwin/po/ca/docs/kcontrol/windowspecific/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/ca/docs/kcontrol/windowspecific/index.docbook)

**Purpose**
- Catalan DocBook manual page for KWin “Window Rules” (`Regles de les finestres`) in KDE System Settings.
- Explains how users define per-window behavior overrides (matching criteria + enforced attributes), with quick start, reference, examples, and app workarounds.

**Important symbols / configuration**
- DocBook metadata: `book id="windowspecific"`, `lang="&language;"`, `releaseinfo` = Plasma 5.8, date = 2016-06-23.
- Entity/DTD wiring: KDE DocBook DTD `kdedbx45.dtd`; heavy entity usage (`&kwin;`, `&kde;`, `&FDLNotice;`, translator/credits entities).
- Core conceptual config model documented:
  - Rule matching fields: window class, secondary class, role, type, title, machine.
  - Match operators: ignore/exact/substring/regex (Qt regex reference).
  - Attribute policy modes: `No afecta`, `Aplica inicialment`, `Recorda`, `Força`, `Aplica ara`, `Força temporalment`.
  - Rule evaluation order: top-to-bottom; first matching rule wins per conflicting attribute.
- Rich chapter IDs and cross-links (`linkend`) covering editor usage, attributes, examples, and workarounds.

**Dependencies**
- External schema/tooling: KDE DocBook XML V4.5 variant DTD and shared entity catalog.
- Asset dependencies: many PNGs via `imagedata fileref=...` in same doc set.
- External links: KDE UserBase source page/history, Qt regex docs, KDE bugzilla issue.

**Integration role**
- Serves as localized end-user documentation for the KWin rules KCM (`kcontrol/windowspecific`) in Catalan.
- Likely built into KDE docs/help packaging and linked from System Settings help flows.
- Also acts as a localized adaptation of older UserBase content (“converted and updated” note).

**Risks**
- Version drift: content anchored to Plasma 5.8 (2016), while runtime references include newer terms like `kcmshell6`; potential mixed-era instructions.
- Technical drift: references `qregexp` (Qt5-era regex docs), which may be outdated versus current Qt regex APIs.
- Localization quality risk: some Catalan strings look mechanically converted/awkward; possible clarity issues for users.
- Maintenance fragility: large single file with many anchors/images; easy to introduce broken `linkend`/`fileref` during edits.
- Semantic usability risk: negative toggles (for example “Ignore taskbar = No”) are explicitly confusing and need careful wording.

**Study notes**
- Treat this file as documentation logic, not code logic: the key is the rule engine mental model (match scope + attribute enforcement + order precedence).
- For future auditing, verify:
  - all `linkend` targets resolve,
  - all image assets exist,
  - terminology aligns with current KWin/KCM UI labels,
  - examples still match current behavior (focus-stealing, compositor blocking, window typing).

