# Research: sources/desktop/kwin/po/pt_BR/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011127-62907356267d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/kwin/po/pt_BR/docs/kcontrol/windowspecific/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/pt_BR/docs/kcontrol/windowspecific/index.docbook)

**Purpose**
Portuguese (Brazil) DocBook manual for KWin Window Rules (`Regras das janelas`). It explains how users define per-window matching criteria and override behavior (geometry, stacking, focus, visibility, compositing), with step-by-step GUI workflows and troubleshooting/workaround examples.

**Important symbols and configuration**
- DocBook/KDE framing: `<!DOCTYPE book ... "dtd/kdedbx45.dtd">`, `<book id="windowspecific" lang="&language;">`.
- Localization/entities: `% Brazilian-Portuguese "INCLUDE"`, KDE entities like `&kwin;`, `&kde;`, `&underFDL;`.
- Metadata signals age/scope: `<date>23/06/2016</date>`, `<releaseinfo>Plasma 5.8</releaseinfo>`.
- Core conceptual IDs used for cross-links: `rule-evaluation`, `window-matching`, `window-attributes`, `parameters`, `examples`, `application-workarounds`.
- Rule semantics documented explicitly:
  - Evaluation order top-to-bottom.
  - Per-attribute conflict resolution prefers the first matching rule in list order.
  - Parameter modes: `Não afetar`, `Aplicar inicialmente`, `Lembrar`, `Forçar`, `Aplicar agora/Forçar temporariamente`.

**Dependencies**
- KDE DocBook toolchain and entity sets (`kdedbx45.dtd`, shared KDE entities/index macros).
- Local screenshot/image assets referenced via `fileref="*.png"` (documentation build/runtime dependency).
- External references:
  - KDE UserBase KWin Rules page/history.
  - Qt regex docs (`qregexp` page).
  - KDE bug report link (Emacs fullscreen resize issue).

**Integration role**
This file is the pt_BR localized user documentation for the KWin window-rules KCM. It likely feeds KDE help packaging and in-product help navigation for System Settings window behavior/rules.

**Risks**
- Version drift: content anchored to Plasma 5.8 may not fully match current KWin UI/behavior.
- Terminology/API drift: references `QRegExp` docs (legacy in Qt ecosystem), while newer stacks prefer newer regex APIs.
- Possible internal inconsistency from mixed-era edits (older release metadata plus newer command mention like `kcmshell6`).
- Documentation correctness depends on many screenshots; missing/renamed assets would degrade usability.
- Duplicate/near-duplicate topic naming (`window-matching` vs `window-matching0`) can increase maintenance/linking confusion.

**Study notes**
- The most critical behavior to retain when studying KWin rules is precedence: list order and first-applicable attribute win.
- Matching strategy is intentionally layered (class/role/type/title/machine + operator mode), enabling broad app rules plus narrow child-window overrides.
- Examples encode reusable patterns:
  - Workspace pinning + size/position initialization.
  - Child-window exception handling (Kopete).
  - Pager/taskbar visibility overrides.
  - Focus-stealing control and composition-lock workarounds.


