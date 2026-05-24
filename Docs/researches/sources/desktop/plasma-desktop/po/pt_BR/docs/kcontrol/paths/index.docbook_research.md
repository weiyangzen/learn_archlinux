# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/paths/index.docbook

Source group: `group-012221-9dfa4b10656c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/paths/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/paths/index.docbook)

### Purpose
Portuguese (Brazil) DocBook help page for the Plasma System Settings “Paths/Locations” module. It explains what each user-directory path setting does (Desktop, Documents, Downloads, Videos, Images, Music) and behavior when applying changes.

### Important symbols / configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5 variant, so build/render depends on KDE doc toolchain conventions.
- Internal entities:
  - `% addindex "IGNORE"` (index behavior toggle).
  - `% Brazilian-Portuguese "INCLUDE"` plus `lang="&language;"` (language-selection pattern used by KDE localized docs).
- KDE entities used in content: `&plasma;`, `&kde;` (resolved externally by doc build).
- Metadata anchors:
  - `id="paths"`
  - `<date>05/09/2021</date>`
  - `<releaseinfo>Plasma 5.22</releaseinfo>`
- Media reference: `fileref="paths.png"`.

### Dependencies
- DTD: `dtd/kdedbx45.dtd`.
- Entity catalogs for KDE terms (`&plasma;`, `&kde;`, `&language;`).
- Localized screenshot asset `paths.png`.
- KDE documentation generation pipeline that transforms DocBook into end-user help.

### Integration role
This file is part of `po/pt_BR/docs/...`, so it integrates as localized end-user documentation, not runtime logic. It supports UX discoverability for path-related settings in Plasma’s control module and should track UI labels and behavior of that module.

### Risks
- Staleness risk: content tied to `Plasma 5.22`; UI/options may have changed in newer Plasma versions.
- Localization consistency risk: UI label text must match actual translated UI strings.
- Linguistic quality issue: “Caminho dos imagens” appears grammatically incorrect (expected “das imagens”).
- Asset/build risk: missing or moved `paths.png` or unresolved entities can break rendered docs.

### Study notes
- The note about auto-mounted units being reset on Plasma restart documents an important behavioral constraint worth cross-checking against current implementation.
- “Apply” flow explicitly describes move-vs-don’t-move prompt; this is a key user-impact behavior to validate when auditing docs vs current UI.


