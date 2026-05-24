# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/kcm_recentFiles/index.docbook

Source group: `group-012338-a48fbc288f9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/kcm_recentFiles/index.docbook`

### Purpose
Turkish DocBook help page for the Plasma System Settings module **“Son Kullanılan Dosyalar”** (Recent Files). It explains user-facing privacy/history controls for opened files and related cleanup actions.

### Important symbols/configuration
- XML DocBook article with KDE DocBook 4.5-based DTD:
  `"-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN"` and `dtd/kdedbx45.dtd`.
- Localization entity setup:
  - `<!ENTITY % Turkish "INCLUDE">` indicates this is the Turkish variant.
  - `<article ... lang="&language;">` relies on shared language entity definitions.
- Module identity and release metadata:
  - `<article id="kcm_recentFiles">`
  - `<releaseinfo>Plasma 6.0</releaseinfo>`
  - `<date>2023‒11‒30</date>`
- UI strings documented include:
  - `Geçmişi tut`, `Geçmişi Temizle`
  - Forget actions: “Son bir saati unut”, “Son iki saati unut”, “Son bir günü unut”, “Her şeyi unut”
  - Scope controls: “Tüm uygulamalar için”, “Yalnızca belirli uygulamalar için”
  - Blocking option: “Listede olmayan uygulamaları engelle”

### Dependencies
- KDE documentation toolchain (DocBook parsing/processing).
- Shared KDE entity definitions (for `&language;`, `&plasma;` and likely standard UI markup entities).
- Translation/localization workflow under `po/tr/docs/...`.

### Integration role
- Serves as localized end-user documentation for the Recent Files KCM in Plasma Desktop.
- Aligns help text with module behavior in System Settings/privacy tracking controls.

### Risks
- Translation drift risk if KCM UI labels or behaviors changed after Plasma 6.0.
- Entity/DTD dependency risk: missing or changed shared entities (`&language;`, `&plasma;`) would break rendering.
- Potential terminology consistency issues across Turkish KDE docs if wording differs from other modules.

### Study notes
- This file is documentation-only; no executable logic.
- Useful for mapping expected UX flows when testing KCM:
  - history retention toggle,
  - time-window cleanup actions,
  - per-application tracking mode,
  - blocking unlisted apps.

