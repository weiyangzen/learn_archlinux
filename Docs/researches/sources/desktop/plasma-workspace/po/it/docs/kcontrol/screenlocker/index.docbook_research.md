# Research: sources/desktop/plasma-workspace/po/it/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012870-cc41f717d036`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/it/docs/kcontrol/screenlocker/index.docbook`

**Purpose**
- Italian DocBook article for KDE Plasma System Settings module “Screen Locker” (`<article id="screenlocker">`).
- Explains user-facing behavior: auto-lock timeout, lock-after-suspend, grace period unlock, manual lock shortcut, and lock-screen background appearance options.

**Important symbols / configuration**
- DocBook/locale scaffolding:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggles: `% Italian "INCLUDE"` and `lang="&language;"`
- Metadata:
  - `<date>2/2/2020</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
  - Translator credits in `<othercredit role="translator">`
- UI labels documented (Italian):
  - `Blocca lo schermo automaticamente`
  - `Dopo il risveglio dalla sospensione`
  - `Consenti lo sblocco senza password per`
  - `Scorciatoia da tastiera`, default `Ctrl+Alt+L`
  - `Aspetto` / `Configura` / `Tipo di sfondo`

**Dependencies**
- KDE DocBook toolchain + KDE entity sets (`&language;`, key entities like `&Ctrl;`, `&Alt;`).
- Plasma Workspace documentation build/packaging path under `po/it/docs/...`.
- Semantically coupled to actual Screen Locker implementation (noted by inline comment: code in `plasma/kscreenlocker`, docs in `plasma/plasma-workspace`).

**Integration role**
- Localization artifact for Italian help/docs surfaced from KDE Help Center/System Settings documentation.
- Bridges UI configuration in KCM to end-user guidance; helps keep translated UX discoverable.

**Risks**
- Potential drift: file is tied to Plasma 5.20-era UI/behavior; labels/options may have changed.
- Cross-repo coupling risk explicitly acknowledged by `FIXME` comment (docs and code in different repos).
- Minor content quality issues:
  - Duplicate keyword `bloccaschermo` in `<keywordset>`.
  - Italian phrasing typo (“senza password di e scegliere...”) suggests translation/editing defect.

**Study notes**
- If validating accuracy, compare each documented label/option against current KCM strings and behavior.
- For localization QA, prioritize terminology consistency for lock vs screensaver semantics (“blocco schermo” vs “salvaschermo”).
- Treat this as user-doc translation, not source logic; behavioral truth lives in `kscreenlocker` code/config modules.

