# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/workspaceoptions/index.docbook

Source group: `group-012351-bfd94d494bc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/workspaceoptions/index.docbook`

### Purpose
Turkish DocBook help page for KDE Plasma “General Behavior” (`workspaceoptions`) settings module. It documents user-facing workspace interaction options (tooltips, OSDs, animation speed, click behavior, scrollbar behavior, middle-click paste, tablet mode).

### Important symbols / configuration
- Doc metadata:
  - `<article id="workspaceoptions" lang="&language;">`
  - `<date>2023-01-30</date>`, `<releaseinfo>&plasma; 5.27</releaseinfo>`
  - Translator credit for Turkish locale.
- Entity/DTD usage:
  - KDE DocBook DTD: `dtd/kdedbx45.dtd`
  - Language/entity toggles via `% Turkish "INCLUDE"` and `lang="&language;"`
  - Product/version entity references like `&plasma;`
- Main setting blocks are in `<variablelist><varlistentry>...` with UI labels in `<guilabel>`, `<guimenu>`, `<guimenuitem>`.

### Dependencies
- KDE documentation toolchain supporting KDE DocBook variant and entities.
- Plasma/KCM UI strings must stay aligned with translated labels in this file.
- Translation/i18n workflow for `po/tr` docs.

### Integration role
Acts as localized end-user documentation for the Workspace Options KCM in Turkish. It complements runtime UI translations by explaining behavioral choices and expected interaction patterns.

### Risks
- Potential UI-doc drift: labels or behavior may change in Plasma while docs remain on 5.27-era wording.
- A likely wording inconsistency: middle-click section says paste from “clipboard” and equates to `Ctrl+V`; on X11/Plasma, middle-click often refers to primary selection semantics, which may differ.
- Minor translation ambiguity risk in tablet-mode descriptions (e.g., “&plasma; kullanıyorsanız...” phrasing may be confusing without broader context).

### Study notes
- Useful file for mapping legacy interaction defaults (single vs double click, scrollbar click mode) and tablet auto-detection policy as described to users.
- For behavior verification, cross-check against current KCM implementation and English upstream doc to detect stale or mismatched translated guidance.

