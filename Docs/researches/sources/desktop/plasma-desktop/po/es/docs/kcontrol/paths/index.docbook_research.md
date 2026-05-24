# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/paths/index.docbook

Source group: `group-012034-d671e905e216`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/paths/index.docbook`

**Purpose**
- Spanish DocBook user documentation for the Plasma System Settings module **“Ubicaciones”** (Paths).
- Explains what each standard user folder path setting controls (Desktop, Documents, Downloads, Videos, Images, Music) and user behavior when applying changes.

**Important symbols / configuration**
- DocBook root and KDE DTD:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
- Localization toggles/entities:
  - `<!ENTITY % Spanish "INCLUDE">` (language selection marker in this localized file)
  - `<article id="paths" lang="&language;">`
- Metadata anchors:
  - `<date>2021-09-05</date>`
  - `<releaseinfo>Plasma 5.22</releaseinfo>`
- UI labeling captured in `<guilabel>` terms:
  - `Ruta del escritorio`, `Ruta de documentos`, `Ruta de descargas`, `Ruta de vídeos`, `Ruta de imágenes`, `Ruta de música`
- Screenshot reference:
  - `<imagedata fileref="paths.png" format="PNG"/>`
- Behavioral note:
  - Auto-mounted-at-login volumes are not valid persistent path targets; reset on Plasma restart.
- Apply workflow:
  - On `Aplicar`, user may choose to move existing contents or switch path without moving files.

**Dependencies**
- KDE DocBook toolchain and `kdedbx45.dtd`.
- Shared entity resolution for `&language;`, `&plasma;`, `&kde;`.
- Companion image asset `paths.png`.
- Source module behavior in Plasma/KCM implementation (this file documents it; does not implement it).

**Integration role**
- Part of `po/es` localized documentation set for Plasma Desktop.
- Supplies end-user help text for the KControl/KCM Paths settings page in Spanish.
- Keeps translator/authorship and release metadata aligned with documentation lifecycle.

**Risks / maintenance concerns**
- Terminology drift risk if UI strings or folder semantics change in newer Plasma versions.
- Potential mismatch with modern XDG user-dir behavior if backend changes but docs are not updated.
- `paths.png` can become stale versus current UI layout.
- Minor language quality issue in “cargar o guardar documentos de o en” (awkward phrasing) may affect clarity.

**Study notes**
- This is documentation-only; no executable logic.
- For behavior validation, cross-check with current KCM Paths code and XDG user-dirs handling.
- If auditing localization quality, compare this Spanish file with the upstream English source to detect semantic omissions or outdated statements.

