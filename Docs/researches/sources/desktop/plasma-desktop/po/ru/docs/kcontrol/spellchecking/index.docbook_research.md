# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012249-0d42239fd61a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/spellchecking/index.docbook`

**Purpose**
- Russian DocBook user documentation for KDE Plasma spell-checking settings (`kcontrol/spellchecking`), describing global defaults used by KDE apps via Sonnet.
- Explains configuration behavior, required backend tools/dictionaries, and ignored-word list management.

**Important symbols / configuration**
- DocBook/DTD setup: `<!DOCTYPE article ... kdedbx45.dtd>`.
- Localization entities: `% Russian "INCLUDE"` and `lang="&language;"` indicate language-specific build path.
- Product entity binding: `<!ENTITY kappname "&sonnet;">` ties the page to Sonnet terminology.
- Metadata anchors: `id="spellchecking"`, `date` = 2021-04-08, `releaseinfo` = Plasma 5.20.
- User-facing options documented:
  - Default language dictionary selection.
  - Automatic language detection (heuristic-based).
  - Spell checking as you type.
  - Skip all-uppercase words.
  - Skip run-together words.
  - Ignored words add/remove/apply/default workflow.

**Dependencies**
- KDE documentation toolchain that consumes KDE DocBook variant + entities.
- Sonnet framework in KDE applications.
- External spell backends referenced explicitly: Aspell, Hspell, Hunspell, plus installed language dictionaries.

**Integration role**
- Acts as localized help content for Plasma/KControl spell-check module.
- Bridges UI controls and expected behavior for Russian-speaking users.
- Documents that module-level defaults can be overridden per application, clarifying global-vs-local settings.

**Risks / maintenance concerns**
- Version drift risk: text is labeled Plasma 5.20; behavior/UI may differ in newer Plasma/Sonnet releases.
- External links may decay or redirect over time.
- Terminology consistency risk across translations (option labels must match actual UI strings).
- Heuristic-language-detection description may become inaccurate if Sonnet internals change.

**Study notes**
- This is descriptive documentation, not executable logic; key research value is mapping UI options to Sonnet behavior assumptions.
- Useful cross-check target: current Sonnet/KCM option names and whether “run-together words” and ignored-word UX still match current implementation.


