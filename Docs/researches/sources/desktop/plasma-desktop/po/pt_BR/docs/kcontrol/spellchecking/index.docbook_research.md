# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012224-2ea99d36decf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/spellchecking/index.docbook`

- **Purpose**
  - Brazilian Portuguese DocBook article for KDE Plasma’s Spell Checking control module.
  - Documents global default spell-check behavior used by KDE apps via Sonnet, including language choice, auto-detection, auto-check, ignore rules, and ignored-word list management.

- **Important symbols / configuration**
  - DocBook setup: `<!DOCTYPE ... kdedbx45.dtd>`, entities like `&sonnet;`, `&kde;`, `&language;`.
  - Document identity: `<article id="spellchecking" lang="&language;">`, section ids `spellchecker`, `spell-options`.
  - Release metadata: `<date>08/04/2021</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
  - User-facing options captured as `<guilabel>` entries:
    - `Idioma padrão`
    - `Ativar a detecção automática do idioma`
    - `Verificação ortográfica automática habilitada por padrão`
    - `Ignorar palavras com todas as letras em maiúsculo`
    - `Ignorar palavras coladas`
  - Ignored words workflow uses `Adicionar`, `Remover`, `Aplicar`, `Padrões`.

- **Dependencies**
  - Runtime spell backends explicitly referenced: GNU Aspell, Hspell, Hunspell, plus language dictionaries.
  - Uses KDE DocBook entity infrastructure/macros (`&LMB;`, `&etc;`, author entities), so it depends on KDE documentation build tooling and shared entity catalogs.

- **Integration role**
  - Acts as localized help content for KDE System Settings/KControl spell-checking module.
  - Aligns UI labels and behavior explanations with Sonnet-backed spell-check settings in KDE applications.

- **Risks / quality concerns**
  - **Behavior wording ambiguity** in “Ignorar palavras coladas”: text says selected option treats joined words as errors, but example/tip implies reduced false positives; this may confuse users and could indicate translation drift or source inconsistency.
  - External links include `http` endpoints (Aspell/Hspell), which may age or redirect.
  - Version pinning to Plasma 5.20 suggests potential mismatch with newer UI behavior.

- **Study notes**
  - This is translation-facing UX documentation rather than implementation logic.
  - High-value follow-up is cross-checking these labels and semantics against current Sonnet/KCM UI strings and upstream (likely English) source DocBook to resolve the “palavras coladas” inconsistency.

