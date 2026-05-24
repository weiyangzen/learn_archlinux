# Research: sources/desktop/plasma-desktop/po/sr/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012287-4a1a0f9e7d56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sr/docs/kcontrol/spellchecking/index.docbook`

### Purpose
Serbian (`sr`) DocBook documentation page for KDE/Plasma spell-checking settings (`Правописар`), describing global Sonnet-based spellchecker defaults, behavior options, and ignored-word list management in the control module UI.

### Important symbols and configuration
- XML/DocBook framing:
  - `<!DOCTYPE article ... kdedbx45.dtd>` indicates KDE DocBook 4.5-based variant.
  - `<article id="spellchecking" lang="&language;">` defines page identity and language binding.
- Localization entities:
  - `% Serbian "INCLUDE"` language switch in DTD subset.
  - `kappname-*` entities define Serbian grammatical forms of app name (`Сонет`) for case-sensitive reuse.
- Metadata:
  - `<date>9. 4. 2015.</date>`, `<releaseinfo>Плазма 5.3</releaseinfo>`.
  - Translator credit and keyword set (`КДЕ`, `правопис`, `речник`).
- Documented option keys (UI labels):
  - Default language selection.
  - Auto language detection.
  - Auto spell-check on by default.
  - Skip all-uppercase words.
  - Skip run-together/compound words.
  - Ignore-word list add/remove/reset/apply flows.

### Dependencies
- Doc toolchain: KDE DocBook DTD/entities (`kdedbx45.dtd`, `&language;`, `&Lauri.Watts.mail;`).
- Runtime feature dependency described in text:
  - Sonnet frontend with backend spell engines (Aspell/Hspell/Hunspell) plus language dictionaries.
- External references use URLs to those backend projects.

### Integration role
- Serves as end-user help content for Plasma/KControl spellchecking module in Serbian locale.
- Encodes UI semantics and expected behavior for options that are globally applied but may be overridden per application.
- Localization artifact likely built into KDE help/docs packaging for `po/sr` documentation set.

### Risks / maintenance concerns
- Staleness risk: metadata tied to Plasma 5.3 (2015); option behavior/UI may have diverged in newer Plasma/Sonnet.
- Link rot/security hygiene: backend links are `http` and may be outdated/unavailable.
- Terminology drift: translated UI labels must stay aligned with current actual strings; mismatch can mislead users.
- Entity coupling: reliance on shared KDE entities means build can fail if expected entity definitions change upstream.

### Study notes
- This file is documentation, not executable logic; research value is in user-facing behavior/contracts.
- Good candidate for cross-check against current English upstream doc to detect outdated options and translation drift.
- If auditing settings behavior, map each `<guilabel>` here to current KCM/Sonnet UI strings and config keys.

