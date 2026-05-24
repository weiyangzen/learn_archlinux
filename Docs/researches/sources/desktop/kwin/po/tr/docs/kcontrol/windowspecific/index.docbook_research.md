# Research: sources/desktop/kwin/po/tr/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011204-55b5324b2107`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/tr/docs/kcontrol/windowspecific/index.docbook`

**Purpose**
- Turkish DocBook manual for KDE Plasma/KWin “Window Rules” (`Pencere Kuralları`).
- Explains how users define per-window matching rules and enforce window behavior (position, size, stacking, focus, appearance, etc.).
- Includes step-by-step examples and app-specific workarounds (Kopete, KNotes, Thunderbird, Emacs/gVim).

**Important symbols / configuration**
- DocBook root: `<book id="windowspecific" lang="&language;">`.
- Entity/DTD setup:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `%Turkish "INCLUDE"`, `%addindex "IGNORE"`.
- Core structural anchors used for internal linking:
  - `window-specific`, `kwin-rule-editor`, `rule-evaluation`, `window-matching0`, `window-attributes1`, `examples`, `application-workarounds`.
- Rule model documented in content:
  - Matching criteria: class, role, type, title, machine; operators: exact/substr/regex.
  - Attribute policy modes: `Etkileme`, `Başlangıçta Uygula`, `Anımsa`, `Zorla`, `Şimdi Uygula`, `Geçici Olarak Zorla`.
  - Evaluation order: top-to-bottom; conflicting attribute resolved by first matching rule in list.

**Dependencies**
- KDE DocBook toolchain/entities (`&kwin;`, `&plasma;`, `&systemsettings;`, `&FDLNotice;`, `&documentation.index;`).
- Referenced screenshot assets (`kwin-rule-editor.png`, `kwin-detect-window.png`, etc.) must exist in the doc resource set.
- External links:
  - KDE UserBase KWin Rules page/history
  - Qt regex doc (`qregexp`)
  - KDE bug tracker entry for fullscreen resize issue.

**Integration role**
- Localized end-user documentation under `po/tr` for KWin/KControl docs.
- Feeds KDE help/manual output; affects documentation UX and translator-maintained guidance, not runtime compositor logic.
- Internal `linkend` graph ties sections into a navigable help book.

**Risks / quality concerns**
- Version drift: metadata says Plasma 5.8 (2016), so some UI paths/options may differ in newer Plasma/KWin.
- Mixed legacy reference: points to Qt5 `QRegExp` docs, potentially outdated for modern Qt regex APIs.
- Link hygiene issue visible in source: bug URL contains whitespace (`show_bug.cgi? id=252314`) and may fail in strict parsers.
- Inconsistent anchor naming (`window-matching0`, `window-attributes1`) can reduce maintainability for translators/editors.

**Study notes**
- Key conceptual takeaway is precedence + rule ordering: more specific rules should be placed above broader app rules.
- “Detect Window Properties” is the practical workflow centerpiece; most examples are built around it.
- The doc encodes nuanced behavior differences between “apply once,” “force,” and “remember,” which are critical when reproducing rule behavior in tests or support docs.

