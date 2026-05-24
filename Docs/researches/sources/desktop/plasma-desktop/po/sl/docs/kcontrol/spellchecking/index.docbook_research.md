# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012277-24729f478bee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/spellchecking/index.docbook`

**Purpose**
- Slovenian DocBook documentation page for KDE Plasma spell-checking settings (`kcontrol` module context).
- Explains global Sonnet spell-check defaults, behavior toggles, and ignored-words list management for users.

**Important symbols / configuration**
- `<!ENTITY kappname "&sonnet;">` ties app naming to Sonnet.
- `article id="spellchecking"` and `sect1 id="spellchecker"` define document anchors/IDs.
- Metadata: `<date>08.04.2021</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
- Key UI options documented:
- `Privzet jezik` (default dictionary/language selection).
- `Omogoči samodejno zaznavanje jezika` (auto language detection via heuristics).
- `Samodejno preverjanje črkovanja je privzeto omogočeno` (as-you-type checking).
- `Preskoči vse besede z velikimi črkami` (skip all-caps words).
- `Preskočite skupne besede` (skip run-together/compound words).
- Ignored words workflow: `Dodaj`, `Odstrani`, `Potrdi`, `Privzete vrednosti`.

**Dependencies**
- DocBook KDE DTD: `dtd/kdedbx45.dtd`.
- KDE DocBook entities/macros (`&sonnet;`, `&kde;`, `&GNU;`, `&LMB;`, `&etc;`).
- Runtime tools referenced by docs: Aspell, Hspell, Hunspell plus language dictionaries.

**Integration role**
- Part of `po/sl` localized documentation set; contributes Slovenian help content for Plasma control-center spell-check settings.
- Documents defaults that apply across KDE apps using Sonnet, while noting per-application overrides.

**Risks / maintenance concerns**
- External links use `http` for Aspell/Hspell; may be outdated/insecure or dead over time.
- Translation/UI drift risk if actual setting labels in Plasma change and docs are not updated.
- Heuristic description for auto language detection may become inaccurate if Sonnet internals evolve.

**Study notes**
- Good source for mapping user-visible Slovenian labels to core Sonnet behaviors.
- Confirms scope distinction: global defaults vs app-level override.
- Useful when auditing localization completeness for spell-check UX and help pages.

