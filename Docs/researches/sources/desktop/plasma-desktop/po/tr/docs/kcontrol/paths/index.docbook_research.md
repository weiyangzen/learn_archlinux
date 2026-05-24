# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/paths/index.docbook

Source group: `group-012346-d878bc17a122`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/paths/index.docbook`

**Purpose**
- Turkish DocBook help page for the Plasma “Paths/Locations” KControl module.
- Explains user-facing behavior for configuring default folders (Desktop, Documents, Downloads, Videos, Pictures, Music).

**Important symbols / configuration**
- Doc type and entities:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` (KDE DocBook 4.5 variant)
  - Language toggling via entity block (`<!ENTITY % Turkish "INCLUDE">`, article uses `lang="&language;"`).
- Metadata:
  - `id="paths"`, title `Konumlar`, date `2021‒09‒05`, release `Plasma 5.22`.
  - Translator credit (`Emir SARI`) and keywords for indexing.
- UI terms mapped in content:
  - `Masaüstü yolu`, `Belgeler yolu`, `İndirilenler yolu`, `Videolar yolu`, `Resimler yolu`, `Müzik yolu`.
  - Action flow mentions `Uygula` and move-vs-don’t-move dialog.
- Media dependency:
  - Screenshot reference `paths.png`.

**Dependencies**
- KDE DocBook toolchain + DTD (`kdedbx45.dtd`).
- KDE entity set usage (`&plasma;`, `&kde;`, `&language;`).
- Localized docs packaging that resolves `paths.png` and entity definitions at build/render time.

**Integration role**
- Serves as localized end-user documentation bundled with Plasma Desktop docs under Turkish `po/tr`.
- Aligns System Settings UI labels and expected behavior for the Paths module, including the automount warning note.

**Risks / maintenance concerns**
- Version drift risk: text is tied to `Plasma 5.22`; UI/behavior may differ in later Plasma releases.
- Translation drift risk if upstream English source changes and this file is not re-synced.
- Build/render fragility if entity definitions or `paths.png` are missing.
- Date uses a Unicode figure dash (`‒`), which can be inconsistent with tooling expecting ASCII hyphen.

**Study notes**
- This file is descriptive documentation only; no executable logic.
- The most behavior-specific statement is the automounted-drive warning and the “move content” prompt after path changes, which should be cross-checked against current module behavior when validating docs.

