# Research: sources/desktop/plasma-desktop/po/pt/docs/kcontrol/paths/index.docbook

Source group: `group-012200-0a8a586f3cd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt/docs/kcontrol/paths/index.docbook`

### Purpose
Portuguese DocBook article for KDE/Plasma System Settings module **“Locais”** (Paths), documenting user-configurable default folders (Desktop, Startup, Documents, Downloads, Movies, Pictures, Music) and behavior when applying path changes.

### Important symbols / configuration
- XML DocBook article root: `<article id="paths" lang="&language;">`.
- DTD and entities:
  - `kdedbx45.dtd` (KDE DocBook variant).
  - `%Portuguese "INCLUDE"` marks language inclusion in this translation file.
- Metadata:
  - `<date>2016-08-21</date>`, `<releaseinfo>Plasma 5.7</releaseinfo>`.
  - Translator credit (`José Pires`) in `<othercredit role="translator">`.
- UI semantic tags used for rendering/consistency:
  - `<guilabel>`, `<guibutton>`, `<filename class="directory">`.
- Screenshot binding:
  - `<imagedata fileref="paths.png" format="PNG"/>` (external asset dependency).

### Dependencies
- KDE DocBook toolchain expecting KDE-specific DTD/entities (e.g., `&plasma;`, `&kde;`, `&language;`).
- Localization/document build pipeline under `po/pt`.
- Presence of `paths.png` in expected docs asset path.

### Integration role
Acts as end-user help content for the KDE Control module that manages standard user-directory paths. It aligns translated documentation with Plasma UI labels and explains the “Apply” flow including optional file move to new location.

### Risks
- **UI drift risk**: Labels in docs may diverge from current Plasma UI wording.
- **Version staleness**: Explicitly tied to Plasma 5.7 (2016), potentially outdated for newer releases.
- **Entity/build fragility**: Missing KDE entities/DTD can break doc generation.
- **Asset coupling**: Missing/renamed `paths.png` breaks screenshot rendering.
- **Path semantics ambiguity**: Translation nuance (e.g., Startup/Desktop folder behavior) must stay consistent with actual module behavior.

### Study notes
- Useful reference for mapping KDE “standard locations” UX to localized documentation.
- Shows classic KDE DocBook authoring pattern: metadata + variable list of settings + apply-action explanation.
- If researching behavior changes, compare this file against newer locale/source docs for renamed folders, XDG directory handling, and current Plasma settings workflow.

