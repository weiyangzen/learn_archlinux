# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-012365-e35a84851a1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/uk/docs/kcontrol/kcmactivities/index.docbook`

**Purpose**  
Ukrainian DocBook manual page for KDE Plasma System Settings module **KCM Activities** (“Простори дій”). It explains what Activities are, how to configure them, and how switching/shortcuts work.

**Important symbols and configuration**  
- Root metadata: `<article id="kcmactivities" lang="&language;">`, `<date>12 квітня 2021 року</date>`, `<releaseinfo>Плазма 5.20</releaseinfo>`.
- DocBook setup: KDE DocBook 4.5-based DTD via `dtd/kdedbx45.dtd`; conditional language entity block (`% Ukrainian "INCLUDE"`).
- Section anchors used for internal navigation:
  - `activities`
  - `activities-intro`
  - `activities-main`
  - `activities-switching`
- UI/documentation elements described:
  - Activity icon, name, description, privacy toggle, per-activity switching shortcut.
  - “Create…” and delete/configure actions.
  - Switching behavior option for remembering current virtual desktop.
- Referenced assets: `configure.png`, `edit-delete.png`.
- External help link: `help:/fundamentals/shortcuts.html`.

**Dependencies**  
- KDE DocBook toolchain and DTD/entity resolution.
- Shared entities like `&language;` and `&kde;`.
- Image files referenced by `fileref`.
- KDE help URI target for shortcuts documentation.

**Integration role**  
Serves as localized end-user help content for Plasma’s Activities KCM in the Ukrainian docs tree under `po/uk/docs/...`, tied to in-app/module documentation and KDE Help Center output.

**Risks**  
- Version drift: content is explicitly for Plasma 5.20 and may lag newer UI/behavior.
- Broken rendering/help if linked images or help URI targets move.
- Localization consistency risk if UI labels change upstream but translation text is not updated.

**Study notes**  
- Best entry points for edits: section IDs and `<variablelist>` option descriptions.
- Verify translated labels exactly match current UI strings to reduce user confusion.
- Recheck keyboard-shortcut guidance against current KDE fundamentals docs.

