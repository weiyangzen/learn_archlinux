# Research: sources/desktop/plasma-desktop/po/it/docs/kcontrol/paths/index.docbook

Source group: `group-012122-7a5289c9f24d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/it/docs/kcontrol/paths/index.docbook`

### Purpose
Italian DocBook help article for Plasma System Settings module **“Posizioni”** (Paths), explaining configurable user folders (Desktop, Documents, Downloads, Videos, Images, Music) and behavior when changing them.

### Important symbols / configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5-based DTD binding.
- Entity toggles:
  - `% addindex "IGNORE"`: index-generation control.
  - `% Italian "INCLUDE"`: language include switch (“change language only here”).
- `<article id="paths" lang="&language;">`: stable document id + language via shared entity.
- Metadata: `<date>2021-09-05</date>`, `<releaseinfo>Plasma 5.22</releaseinfo>`.
- UI-facing keys documented via `<guilabel>` terms:
  - `Percorso desktop/documenti/scaricamenti/video/immagini/musica`.
- Behavior note:
  - Auto-mounted-at-login devices cannot be used as paths; reset at Plasma restart.
- Post-change flow:
  - On `Applica`, user chooses move-existing-content vs keep files in old location.

### Dependencies
- KDE DocBook toolchain + `kdedbx45.dtd`.
- KDE entity catalog (e.g., `&plasma;`, `&kde;`, `&language;`).
- Localized screenshot asset: `paths.png`.

### Integration role
Lives under `po/it/docs/...`, so this is localized end-user documentation integrated into Plasma desktop docs/help packaging for Italian users, aligned to the Paths control module in System Settings.

### Risks
- Version drift: text is anchored to Plasma 5.22 and may not match newer UI/options.
- Translation drift vs upstream source can cause semantic mismatch.
- Screenshot staleness can reduce trust if UI changed.
- Device-mount limitation wording is behavior-sensitive; could become inaccurate if backend policy changes.

### Study notes
- Compare with upstream/base-language `index.docbook` to detect untranslated or outdated segments.
- Validate entity resolution in build context (`&language;`, product entities).
- Confirm whether all six folder labels still map 1:1 to current module fields in latest Plasma.

