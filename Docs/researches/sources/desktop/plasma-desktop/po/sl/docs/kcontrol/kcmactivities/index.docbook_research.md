# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kcmactivities/index.docbook

Source group: `group-012268-9ae3969b1a3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kcmactivities/index.docbook`

**Purpose**
- Slovenian DocBook user documentation for KDE Plasma System Settings module `kcmactivities` (Activities).
- Explains concepts (multiple activity contexts, optional privacy), and user-facing configuration flow in two tabs: `Dejavnosti` (Activities) and `Preklapljanje` (Switching).

**Important symbols / configuration**
- Document root and metadata: `<article id="kcmactivities" lang="&language;">`, `<date>12.04.2021</date>`, `<releaseinfo>Plazma 5.20</releaseinfo>`.
- Localization control via entities in DOCTYPE block: `% Slovenian "INCLUDE"` and `lang="&language;"`.
- Internal anchors used for navigation: `activities`, `activities-intro`, `activities-main`, `activities-switching`.
- UI-label content mapped to translated strings: `Ikona`, `Ime`, `Opis`, `Zasebnost`, `Bližnjica za preklop`, `Ustvari novo...`, etc.
- Media dependencies declared via `fileref`: `configure.png`, `edit-delete.png`.
- External help link dependency: `help:/fundamentals/shortcuts.html`.

**Dependencies**
- KDE DocBook toolchain/DTD: `dtd/kdedbx45.dtd` and KDE entity resolution (`&plasma;`, `&kde;`, `&language;`).
- Matching UI assets (`configure.png`, `edit-delete.png`) in expected doc resource paths.
- Upstream KDE Fundamentals shortcuts documentation target.

**Integration role**
- Part of localized (`po/sl`) end-user docs for Plasma Desktop.
- Serves as a translation-layer artifact tied to KCM Activities UI strings and behavior; likely built into localized help packages/manuals.

**Risks**
- Version drift: content references Plasma 5.20; behavior/labels may differ in newer Plasma releases.
- Translation/UI mismatch risk if upstream labels or workflow changed.
- Broken doc rendering risk if image files or `help:/` target are moved/renamed.
- Privacy wording is user-sensitive; incorrect translation could misrepresent tracking behavior.

**Study notes**
- Compare against current upstream (likely English) `kcmactivities` doc to detect stale sections.
- Verify translated labels exactly match current Slovenian UI strings in the KCM.
- Validate link target and image references during doc build/runtime help lookup.
- Track whether “remember virtual desktop per activity” still requires restart in current Plasma versions.

