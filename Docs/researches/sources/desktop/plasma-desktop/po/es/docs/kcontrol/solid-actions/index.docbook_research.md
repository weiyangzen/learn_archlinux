# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/solid-actions/index.docbook

Source group: `group-012035-b21b66632d7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/solid-actions/index.docbook`

### Purpose
Spanish DocBook user documentation for the Plasma System Settings module “Acciones de dispositivos” (Solid device actions). It explains how users add/edit/remove actions triggered when new hardware is connected, including condition-tree logic.

### Important symbols / configuration
- DocBook setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entities: `%addindex "IGNORE"`, `%Spanish "INCLUDE"`, `lang="&language;"`
- Metadata:
  - `<article id="solid-actions">`
  - `<date>2018-12-10</date>`
  - `<releaseinfo>&plasma; 5.14</releaseinfo>`
- Key section IDs for structure/anchors:
  - `kcm_solid_actions`, `icons-intro`, `add-action`, `edit-action`, `edit-parameter`
- UI semantics documented:
  - Buttons: `Añadir`, `Editar`, `Descartar/No se puede borrar/Eliminar`
  - Parameter types: property match, conjunction, disjunction, device-interface match
  - Evaluators: `Es igual`, `Contiene`
- Assets referenced:
  - `main.png`, `add-action.png`, `edit-action.png`

### Dependencies
- KDE DocBook toolchain and DTD (`kdedbx45.dtd`)
- Localization/entity resolution (`&plasma;`, `&language;`, author entity)
- Screenshot files present at build/package time

### Integration role
Acts as localized end-user help for the Solid Actions KCM in Plasma Desktop docs (`po/es`), aligning UI behavior with Spanish guidance and likely feeding KDE help-center rendering.

### Risks
- Version drift: content is tied to Plasma 5.14 and may not match newer UI/workflow.
- Translation drift versus upstream English source and current UI strings.
- Broken docs build/render if entities or image files are missing/renamed.
- Ambiguity in delete/discard behavior can confuse users if UI labels changed.

### Study notes
- Core conceptual model is a boolean condition tree over device properties/interfaces.
- Distinguishes system-defined actions (discardable changes) vs user-created actions (fully deletable).
- Good candidate for comparison against current Plasma docs/UI to detect outdated behavior.

