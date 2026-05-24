# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kded/index.docbook

Source group: `group-012270-fca8a83a1e95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kded/index.docbook`

### Purpose
Slovenian DocBook documentation page for the KDE/Plasma **Background Services** (`kded`) control module in System Settings. It explains what the Service Manager shows and how users can start/stop startup-capable services.

### Important symbols / configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: Uses KDE DocBook 4.5-based variant DTD.
- Entity toggles:
  - `<!ENTITY % Slovenian "INCLUDE">` indicates language include switch for localization build flow.
  - `% addindex "IGNORE"` suggests index-generation behavior is controlled at entity level.
- `<article id="kded" lang="&language;">`: Key document identity and language binding.
- Metadata:
  - `<date>08.04.2015</date>`
  - `<releaseinfo>Plasma 5.3</releaseinfo>`
  - Translator credit (`Luka Puhar`) preserved in `<othercredit role="translator">`.

### Dependencies
- KDE documentation toolchain that resolves:
  - DTD: `dtd/kdedbx45.dtd`
  - shared entities/macros such as `&kde;`, `&language;`.
- Plasma documentation structure under `po/sl/docs/...` for localized output packaging.

### Integration role
- Part of Slovenian (`sl`) localization docs for Plasma desktop.
- Provides user-facing guidance for the KCM managing `kded` services, including:
  - distinction between **on-demand** services and **startup** services,
  - runtime state controls (`Start`/`Stop`),
  - warning about disabling critical services.

### Risks / maintenance concerns
- **Version staleness risk**: content targets Plasma 5.3 (2015); UI labels/behavior may have changed in newer Plasma.
- **Localization drift**: translated UI terms must stay aligned with current actual button/column labels.
- **Entity/DTD fragility**: broken shared entities or DTD path changes can fail doc builds.

### Study notes
- This file is descriptive documentation only (no executable logic).
- Useful anchor points for cross-checking with current KCM UI:
  - sections on `Storitve nalaganja na zahtevo` vs `Storitve zagona`,
  - `Uporabi` column semantics,
  - `Status` transitions (`Ne deluje` ↔ `Poteka`).

