# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-012215-fdf21af498c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/kcmactivities/index.docbook`

**Purpose**
- Brazilian Portuguese (`pt_BR`) DocBook documentation page for KDE Plasma System Settings module `kcmactivities` (“Atividades”).
- Describes user-facing behavior and configuration of Plasma Activities, including privacy and switching behavior.

**Important Symbols / Configuration**
- DocBook article ID: `kcmactivities`; top-level language via `lang="&language;"` with `% Brazilian-Portuguese "INCLUDE"`.
- Metadata:
  - Author: Yuri Chornoivan
  - Translator: Marcus Gama
  - Date: `12/04/2021`
  - Release tag: `Plasma 5.20`
- Major documented UI sections:
  - Tab `Atividades` (`activities-main`): list/manage activities, configure/delete/create.
  - Tab `Alternar` (`activities-switching`): virtual desktop memory per activity + navigation shortcuts.
- Documented activity parameters:
  - `Ícone`, `Nome`, `Descrição`, `Privacidade` (`Não rastrear o uso desta atividade`), `Atalho para alternar`.
- Referenced UI assets: `configure.png`, `edit-delete.png`.
- External help link: `help:/fundamentals/shortcuts.html` (KDE shortcuts fundamentals).

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd` and KDE entity system (`&plasma;`, `&kde;`, `&language;`).
- KDE help infrastructure for `help:/...` URI resolution.
- Screenshot/image assets must exist alongside docs for proper rendering.

**Integration Role**
- Part of `plasma-desktop` localization docs tree under `po/pt_BR`, supplying translated handbook/help content for KCM Activities.
- Acts as user documentation counterpart to the Activities control module UI and behavior in Plasma 5.20-era settings.

**Risks / Maintenance Concerns**
- Version drift risk: content tied to `Plasma 5.20`; UI labels/options may differ in newer Plasma versions.
- Terminology consistency risk in localization (e.g., `Alternância` in intro vs section title `Alternar`).
- If icon filenames or help target paths change, rendered docs may show broken media/links.
- Privacy description is user-critical; mismatches with runtime behavior could create trust/compliance issues.

**Study Notes**
- This is documentation/localization, not executable logic; research value is in mapping documented UX/options to actual KCM implementation.
- Useful anchor IDs for cross-reference: `activities-main`, `activities-switching`.
- Good candidate for doc-vs-UI parity checks when auditing Activities settings behavior.

