# Research: sources/desktop/kwin/po/pt/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011116-d98f47809fec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pt/docs/kcontrol/windowspecific/index.docbook`

- **Purpose:** Portuguese (`pt`) DocBook manual for KWin “Window Rules” in KDE System Settings/KControl, explaining how users create per-window behavior overrides (matching + attributes + precedence), with guided examples and app workarounds.
- **Important symbols/configuration:**
  - Doc type and entities: KDE DocBook 4.5 variant, `%Portuguese "INCLUDE"`, `book id="windowspecific"`, `lang="&language;"`.
  - Metadata: `date 2016-06-23`, `releaseinfo Plasma 5.8` (content is version-scoped).
  - Core anchor structure via `chapter/sect* id=...` (`kwin-rule-editor`, `rule-evaluation`, `window-matching`, `window-attributes`, `examples`, `application-workarounds`), enabling cross-links with `linkend`.
  - Rule model documented explicitly:
    - Match fields: class, role, type, title, machine.
    - Match operators: ignore, exact, substring, regex (`Qt` regex docs linked).
    - Attribute modes: `Não Afectar`, `Aplicar Inicialmente`, `Recordar`, `Obrigar`, `Aplicar Agora`, `Forçar Temporariamente`.
    - Evaluation order: top-to-bottom; first matching rule wins for conflicting attribute settings.
- **Dependencies:**
  - KDE documentation entity set (`&kde;`, `&kwin;`, `&FDLNotice;`, `&underFDL;`, `&documentation.index;`).
  - Local image assets referenced by `imagedata fileref="*.png"`.
  - External links: KDE UserBase, Qt regex docs, KDE Bugzilla.
- **Integration role in repo:**
  - Acts as localized end-user documentation for KWin rule UI/behavior.
  - Connects UI entry points (titlebar menu/System Settings), operational semantics (rule precedence), and practical recipes (Akregator, Kopete, KNotes, Thunderbird, Emacs/gVim workaround).
- **Risks / maintenance concerns:**
  - **Staleness risk:** targets Plasma 5.8; behavior/UI labels may differ in newer Plasma/KWin.
  - **Link rot/security drift:** several `http://` links and old docs endpoints may be outdated.
  - **Tech drift:** regex reference points to older Qt regex API (`QRegExp`) language.
  - **Asset fragility:** many screenshot dependencies; missing files degrade built docs.
  - **Translation consistency:** some wording/orthography and terminology may be mixed or legacy for current PT locale conventions.
- **Study notes:**
  - High-value sections for behavior semantics: `rule-evaluation`, `parameters`, and attribute category chapters.
  - Example chapters encode real troubleshooting patterns (focus stealing, pager/taskbar visibility, per-child-window overrides) useful for mapping docs to observed KWin behavior.


