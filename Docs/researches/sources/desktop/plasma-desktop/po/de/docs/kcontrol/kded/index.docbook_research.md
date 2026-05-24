# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/kded/index.docbook

Source group: `group-012001-af16b2fc3005`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/kded/index.docbook`

**Purpose**
- German DocBook help page for KDE System Settings module **Diensteverwaltung** (KDED/background services).
- Explains two service categories:  
  1. on-demand services (informational only),  
  2. startup services (enable/disable/run-state control).

**Important symbols / configuration**
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: uses KDE DocBook 4.5 variant DTD.
- Internal entity setup:
  - `% German "INCLUDE"` marks language variant selection.
  - `<article id="kded" lang="&language;">` depends on `&language;` entity resolution from DTD/entity files.
- Metadata anchors:
  - `<date>2015-04-08</date>`
  - `<releaseinfo>Plasma 5.3</releaseinfo>`
- UI terms encoded via DocBook tags (`<guilabel>`, `<guibutton>`) for labels like `Benutzung`, `Start`, `Stopp`, `Status`.

**Dependencies**
- KDE DocBook toolchain and `kdedbx45.dtd`.
- KDE entity definitions (`&kde;`, `&language;`) provided externally.
- Translation/documentation build pipeline under `po/de/docs/...`.

**Integration role**
- End-user documentation shipped with/for Plasma desktop help, specifically KDED control module.
- Serves localized UX guidance aligned with System Settings behavior and terminology.

**Risks**
- **Version staleness:** content targets **Plasma 5.3 (2015)**; current UI/workflow may differ.
- **Localization drift:** German labels may diverge from current UI strings, causing user confusion.
- **Entity/DTD fragility:** missing or changed entity definitions can break rendering/build.

**Study notes**
- Verify whether KDED module still exposes the same two lists and `Start/Stop` semantics in current Plasma.
- Compare this German page against upstream English source for synchronization gaps.
- If modernizing, update `releaseinfo`, UI label wording, and caution text based on current service-management behavior.

