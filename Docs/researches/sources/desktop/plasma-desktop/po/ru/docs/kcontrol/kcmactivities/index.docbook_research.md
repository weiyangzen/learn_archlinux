# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-012240-aac9708eb803`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-desktop/po/ru/docs/kcontrol/kcmactivities/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ru/docs/kcontrol/kcmactivities/index.docbook)

- **Purpose**
  - Russian DocBook user documentation for KDE Plasma System Settings module **“Комнаты”** (Activities), explaining concepts and UI behavior for managing activity profiles, switching, and privacy/history behavior.

- **Important symbols / configuration**
  - Document root: `<article id="kcmactivities" lang="&language;">`.
  - Build/l10n controls: DocBook doctype `kdedbx45.dtd`, entities `%Russian "INCLUDE"` and `%addindex "IGNORE"`.
  - Main section IDs used as anchors: `activities`, `activities-main`, `activities-switching`, `activities-privacy`.
  - Declared metadata: date `12 апреля 2021 г.`, `releaseinfo` = `Plasma 5.20`.
  - UI options documented include:
    - Activity icon/name/description/privacy flag.
    - Per-activity shortcut assignment/removal.
    - “Remember current desktop per activity” (restart required).
    - History retention and clear-history scopes.
    - Per-application remember-policy and blocking non-listed apps.
  - Media refs: `configure.png`, `edit-delete.png`.
  - Cross-doc link: `help:/fundamentals/shortcuts.html`.

- **Dependencies**
  - KDE DocBook toolchain and entity resolution (`&plasma;`, `&kde;`, `&language;`).
  - Presence of referenced images in the same doc asset set.
  - KDE help system handling `help:/` URI for shortcuts documentation.

- **Integration role**
  - Part of localized (`po/ru`) Plasma desktop documentation; feeds generated help/manual pages for the KCM Activities module and aligns Russian UI guidance with upstream module behavior.

- **Risks**
  - Version drift: content targets Plasma 5.20 (2021), likely stale against newer Plasma UI/wording.
  - Potential broken rendering if image assets or entity definitions are missing.
  - Cross-help URI (`help:/...`) may fail outside KDE help runtime.
  - Translation/UI-string mismatch risk if module labels changed upstream.

- **Study notes**
  - Structure mirrors three KCM tabs, so this file is useful for mapping UI tab-level behavior quickly.
  - Privacy semantics are explicit and worth checking against current implementation (especially per-app retention and global block behavior).


