# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/paths/index.docbook

Source group: `group-012005-251cfd93643c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/paths/index.docbook`

- **Purpose**
  - German DocBook help article for KDE Plasma System Settings module **“Orte”** (Paths).
  - Explains user-configurable default directories (desktop, documents, downloads, videos, pictures, music) and behavior when applying changes.

- **Important symbols / configuration**
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5-based DTD dependency.
  - Entity toggles:
    - `% German "INCLUDE"`: selects German-language content path.
    - `id="paths"` and `lang="&language;"`: ties document identity + language entity.
  - Metadata:
    - `<date>2021-09-05</date>`, `<releaseinfo>Plasma 5.22</releaseinfo>`.
    - Translator credit (`Burkhard Lück`) in `<othercredit role="translator">`.
  - UI labels documented as `<guilabel>` entries:
    - `Pfad zur Arbeitsfläche`, `Pfad für Dokumente`, `... heruntergeladene Dateien`, `... Videos`, `... Bilder`, `... Musik`.
  - Asset reference: `paths.png` screenshot via `<imagedata fileref="paths.png" format="PNG"/>`.

- **Dependencies**
  - KDE DocBook toolchain and DTD/entity infrastructure (`kdedbx45.dtd`, shared entities like `&plasma;`, `&kde;`, `&language;`).
  - Screenshot file `paths.png` must exist in expected doc asset location.
  - Upstream UI strings and module behavior in Plasma must stay aligned with documented labels/workflow.

- **Integration role**
  - Part of localized (`po/de`) end-user documentation for KControl/System Settings.
  - Serves as user-facing contract for how the Paths module behaves, including:
    - default folder semantics,
    - apply-time move-content dialog,
    - limitation on auto-mounted drives being reset on Plasma restart.

- **Risks / maintenance concerns**
  - **Version drift risk**: release is pinned to Plasma 5.22; UI labels or behavior may have changed later.
  - **Localization drift**: translated labels can desync from real UI text, harming searchability/usability.
  - **Behavioral mismatch risk**: warning about auto-mounted drives is specific and could become stale if backend logic changes.
  - **Asset/link risk**: missing `paths.png` or broken entity definitions breaks doc rendering.

- **Study notes**
  - This file is documentation-only; no executable logic, but it encodes expected UX behavior.
  - For research correlation, compare with:
    - actual Paths module implementation and current Plasma defaults,
    - XDG user-dir handling logic,
    - other locale variants of the same `paths` doc for consistency.

