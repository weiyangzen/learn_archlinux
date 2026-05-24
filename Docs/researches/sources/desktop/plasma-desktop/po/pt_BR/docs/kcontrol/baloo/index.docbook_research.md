# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/baloo/index.docbook

Source group: `group-012210-837fc5b18aa0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/baloo/index.docbook`

### Purpose
Portuguese (Brazil) DocBook help page for the Plasma System Settings “File Search” module (Baloo). It explains what Baloo indexing does and how users configure indexing scope and behavior.

### Important symbols / configuration surfaced
- Doc metadata:
  - `article id="baloo"`, localized `lang="&language;"`
  - Date: `30/01/2023`
  - Release tag: `Plasma 5.27`
- Core user-facing toggles documented:
  - **Habilitar pesquisa de arquivos** (enable Baloo file search integration)
  - **Também indexar conteúdo de arquivo** (index file contents, not just names/metadata)
  - **Indexar arquivos e pastas ocultas**
- Folder-scope controls:
  - Per-folder state: **Indexado** / **Não indexado**
  - Add/remove folder indexing via:
    - **Iniciar a indexação de uma pasta...**
    - **Parar a indexação de uma pasta...**
    - trash/remove action in list
- Behavioral defaults documented:
  - `$HOME` indexed by default
  - Removable media not indexed by default
  - Hidden files defined as names starting with `.`

### Dependencies and referenced components
- DocBook KDE DTD: `kdedbx45.dtd`
- KDE docs entity system (`&systemsettings;`, `&krunner;`, `&dolphin;`, `&kde;`, `&plasma;`, `&kfind;`)
- Baloo backend behavior
- External reference link: KDE community Baloo configuration page (`community.kde.org/Baloo/Configuration`)

### Integration role
This file is user documentation in the `po/pt_BR` tree, so it acts as localized help content for Plasma desktop settings UI. It aligns GUI labels, defaults, and operational expectations for Portuguese-speaking users.

### Risks / maintenance concerns
- **Translation drift risk**: UI labels/options may change in newer Plasma versions, causing mismatch with documented strings.
- **Version staleness**: Marked for Plasma 5.27; semantics may differ in Plasma 6+.
- **External link fragility**: Community wiki URL may move or content may change.
- **Behavioral assumptions**: Defaults (e.g., `$HOME` only, removable media excluded) need periodic verification against current Baloo behavior.

### Study notes
- This is descriptive user guidance, not implementation logic.
- Best cross-check targets when validating: KCM File Search UI strings, Baloo config defaults, and current docs in upstream English source for parity.

