# Research: sources/desktop/plasma-desktop/po/id/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012099-8859c3e0b481`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/id/docs/kcontrol/spellchecking/index.docbook`

### Purpose
Indonesian DocBook translation for KDE/Plasma “Spell Checking” settings documentation (`article id="spellchecking"`). It explains global default spell-check behavior for KDE apps using Sonnet, plus ignore-list management.

### Important Symbols / Configuration
- DocBook/entities:
  - `<!ENTITY % Indonesian "INCLUDE">` marks Indonesian language variant.
  - `<!ENTITY kappname "&sonnet;">` binds app name to Sonnet entity.
  - `<article id="spellchecking" lang="&language;">` ties into localization/entity-driven language resolution.
- Metadata:
  - `<date>09-04-2015</date>`, `<releaseinfo>Plasma 5.3</releaseinfo>` (historical context).
- Core UI options documented:
  - `Bahasa baku` (default dictionary language selection).
  - `Fungsikan auto-deteksi bahasa` (auto language detection via heuristics).
  - `Pemeriksaan ejaan otomatis...` (as-you-type checking).
  - `Lewati semua kata berhuruf-besar` (skip all-caps words).
  - `Lewati kata majemuk` (skip compound words).
  - Ignore-list actions: `Tambah`, `Hapus`, `Terapkan`, `Baku`.

### Dependencies
- Functional dependency (documented in text): Sonnet frontend plus installed spell backends/dictionaries:
  - GNU Aspell
  - Hspell
  - Hunspell
- Structural dependency: KDE DocBook DTD (`dtd/kdedbx45.dtd`) and KDE entity set (`&kde;`, `&sonnet;`, `&LMB;`, etc.).

### Integration Role
- Part of localized KDE Control Module docs under `po/id`.
- Serves end-user help for KCM spellchecking settings that apply as defaults across Sonnet-enabled KDE applications, while noting per-app override capability.

### Risks / Quality Concerns
- Potential staleness: content tied to Plasma 5.3 (2015), may not reflect current UI/options.
- Link hygiene: uses `http` for Aspell/Hspell URLs; may be outdated/insecure.
- Translation/editing artifacts:
  - Stray quote in section title: `Menghapus sebuah kata dari daftar abai"`.
  - Some phrasing appears literal/awkward; may reduce clarity for users.
- If entities are missing in build context, rendering will fail (standard DocBook entity coupling risk).

### Study Notes
- The doc explicitly describes Sonnet’s language auto-detection heuristics (script/trigram/language ranking), useful for understanding intended behavior.
- Inline comment `<!-- from koffice/kword/opt.docbook 1.6.2-->` suggests legacy text origin; worth tracing for provenance when auditing consistency across translated docs.

