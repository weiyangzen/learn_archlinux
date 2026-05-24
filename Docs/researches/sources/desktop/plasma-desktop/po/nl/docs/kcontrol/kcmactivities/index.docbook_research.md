# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-012167-42f25a061301`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/kcmactivities/index.docbook`

### Purpose
Dutch DocBook user documentation for KDE Plasma’s **Activities** KCM (`kcmactivities`) in System Settings. It explains what activities are, how to create/edit/delete them, and how activity switching behavior and shortcuts are configured.

### Important symbols / configuration
- Document identity and metadata:
  - `<article id="kcmactivities" ...>`
  - `<date>2021-04-12</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Localization/doc infra:
  - DocBook 4.5-based KDE DTD: `dtd/kdedbx45.dtd`
  - Language/entity setup via internal DTD subset (`% Dutch "INCLUDE"`, `lang="&language;"`)
  - Shared author entity usage: `&Freek.de.Kruijf;`
- Main section IDs and structure:
  - `sect1#activities`
  - `sect3#activities-main` (activity list + edit/delete/create)
  - `sect3#activities-switching` (desktop memory per activity + shortcut walking)
- UI strings documented:
  - `Activiteiten`, `Omschakelen`/`Schakelen`, `Nieuw aanmaken...`
  - Config fields: `Pictogram`, `Naam`, `Beschrijving`, `Privacy`, `Sneltoets voor omschakelen`
- Media/link references:
  - `configure.png`, `edit-delete.png`
  - cross-doc help link: `help:/fundamentals/shortcuts.html`

### Dependencies
- KDE DocBook toolchain and entity catalog (for `&language;`, `&plasma;`, `&kde;`, and shared author entities).
- Image assets referenced by `fileref`.
- KDE help system target for `help:/fundamentals/shortcuts.html`.

### Integration role
Part of Plasma Desktop’s Dutch documentation set under `po/nl`, specifically the KCM Activities manual page shown in KDE Help/System Settings docs. It maps UI behavior to user-facing guidance and links into broader KDE fundamentals docs.

### Risks / maintenance concerns
- **Version drift risk:** content is tagged `Plasma 5.20`; behavior/UI may differ in later Plasma versions.
- **Terminology consistency risk:** tab naming appears as both `Omschakelen` (intro) and `Schakelen` (section title), which may confuse readers if UI uses only one term.
- **Asset/link fragility:** missing image files or changed help URL targets would break rendered docs.

### Study notes
- Treat this as localization + UX contract text, not implementation logic.
- If reviewing alongside source UI, verify exact Dutch labels and shortcut/privacy wording against current KCM.
- Check whether “restart required” note for virtual desktop memory is still accurate in current Plasma.

