# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/spellchecking/index.docbook

Source group: `group-012349-1b8fff38e572`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/spellchecking/index.docbook`

- **Purpose:** Turkish DocBook help page for KDE/Plasma spell-checking settings (`article id="spellchecking"`), explaining global Sonnet defaults, backend requirements, runtime options, and ignored-words list management.
- **Important symbols/configuration:** Uses KDE DocBook DTD (`kdedbx45.dtd`), language/entity wiring (`% Turkish "INCLUDE"`, `lang="&language;"`, `kappname=&sonnet;`), metadata (`date 2021-04-08`, `releaseinfo Plasma 5.20`), and option sections under `sect2 id="spell-options"`.
- **User-visible options documented:** default dictionary selection, automatic language detection, automatic spell checking while typing, skip ALL-CAPS words, skip run-together words, plus add/remove ignored words (`Ekle`, `Kaldır`, `Uygula`, `Öntanımlılar`).
- **Dependencies:** Sonnet framework; external spell backends/dictionaries (Aspell, Hspell, Hunspell); KDE entity set/macros (`&kde;`, `&eg;`, `&LMB;`, etc.); help rendering pipeline that resolves shared entities and DocBook transforms.
- **Integration role:** Localized documentation asset in `po/tr` for Plasma desktop docs; complements UI behavior in KDE apps using Sonnet and is likely surfaced via KDE help viewers/manual pages.
- **Risks/quality notes:** Potential UI-doc drift (content tied to Plasma 5.20 from 2021); one apparent typo in label text (`Bitişik sözcükleria atla`); external links include plain `http` for some backends; heavy entity indirection means broken shared entities can fail rendering.
- **Study notes:** Useful reference for expected semantics of spell-check toggles and language-detection heuristics; good candidate to cross-check against current Sonnet/KConfig keys and current UI strings during localization QA.

