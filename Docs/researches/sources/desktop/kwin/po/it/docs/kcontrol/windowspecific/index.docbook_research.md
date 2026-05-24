# Research: sources/desktop/kwin/po/it/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011058-4831b514d302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/it/docs/kcontrol/windowspecific/index.docbook`

**Purpose**
- Italian DocBook manual for KWin “Window Rules” (`Regole delle finestre`) in KDE/Plasma settings.
- Serves as user-facing guidance for defining per-window behavior overrides (matching criteria + enforced attributes).
- Includes quick start, conceptual model, detailed attribute reference, worked examples, and app-specific workarounds.

**Important symbols / configuration**
- XML/DocBook scaffolding:
  - `<!DOCTYPE book ... kdedbx45.dtd>` (KDE DocBook 4.5 variant).
  - Internal entities: `% addindex "IGNORE"`, `% Italian "INCLUDE"`.
  - `<book id="windowspecific" lang="&language;">`.
- Metadata:
  - `<date>2016-06-23</date>`, `<releaseinfo>Plasma 5.8</releaseinfo>`.
  - Translator credit and FDL licensing (`&FDLNotice;`, `&underFDL;`).
- Structural anchors used for cross-linking:
  - Core IDs like `window-specific`, `kwin-rule-editor`, `window-matching0`, `window-attributes1`, `examples`, `application-workarounds`.
- Rule model details documented in-file:
  - Matching operators: `Non importante`, `Esattamente`, `Sottostringa`, `Espressione regolare` (Qt regex).
  - Attribute policy modes: `Non interessata`, `Applica all'inizio`, `Ricorda`, `Imponi`, `Applica adesso`, `Imponi temporaneamente`.
  - Evaluation rule: first rule in list wins for conflicting attributes.

**Dependencies**
- KDE documentation toolchain/entities (`kdedbx45.dtd`, global entity set for `&kwin;`, `&systemsettings;`, `&documentation.index;`, etc.).
- Referenced local image assets via `fileref="*.png"` for screenshots.
- External links:
  - KDE UserBase page/history.
  - Qt regex docs (`qregexp.html`).
  - KDE bug report URL.
- Semantic dependency on KWin features/UI naming (window matching fields, tabs, parameters, global shortcuts module).

**Integration role**
- Acts as localized documentation source under `po/it` for KWin control module docs.
- Bridges UI behavior and user workflows: access paths, rule ordering semantics, and practical recipes.
- Likely compiled into KDE help/documentation output where chapter IDs and links must remain stable.

**Risks / maintenance concerns**
- Version drift: content targets Plasma 5.8 while mentions like `kcmshell6 keys` indicate mixed-era terminology.
- Link rot risk for external URLs (UserBase, Qt5 docs, bug links).
- Screenshot drift risk: referenced UI captures may no longer match current Plasma UI.
- Localization consistency risk for negated toggles (e.g., “Togli … = No” semantics can confuse users).
- Rule semantics are subtle (ordering + per-attribute precedence); translation ambiguity can cause incorrect user configuration.

**Study notes**
- Key conceptual takeaway: KWin applies all matching rules top-down, but per-attribute conflicts resolve to the first matching rule.
- Matching specificity strategy is emphasized (e.g., child-window rules before app-wide rules).
- The “Detect Window Properties” flow is central for robust rule creation; manual entry is secondary.
- Examples cover common advanced use cases: per-desktop pinning, child-window exception handling, pager/taskbar suppression, focus-stealing control, and app bug workarounds (Emacs/gVim fullscreen resize behavior).

