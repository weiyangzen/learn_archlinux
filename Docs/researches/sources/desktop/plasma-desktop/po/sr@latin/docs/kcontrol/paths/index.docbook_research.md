# Research: sources/desktop/plasma-desktop/po/sr@latin/docs/kcontrol/paths/index.docbook

Source group: `group-012299-db29e5c2b9d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/sr@latin/docs/kcontrol/paths/index.docbook`

**Purpose**
Serbian Latin (`sr@latin`) DocBook help page for Plasma System Settings module “Lokacije” (Paths). It explains user-facing directory path settings (Desktop, Autostart, Documents, Downloads, Videos, Pictures, Music) and behavior when applying changes.

**Important symbols / configuration**
- XML/DocBook declaration uses KDE DocBook 4.5 variant DTD: `dtd/kdedbx45.dtd`.
- Locale switch is controlled via entity include:
  - `<!ENTITY % Serbian-Latin "INCLUDE">`
- Article metadata:
  - `article id="paths" lang="&language;"`
  - `date: 21.8.2016`, `releaseinfo: Plasma 5.7`
- UI terms documented via `<guilabel>` entries:
  - `Putanja površi`, `Putanja samopokretanja`, `Putanja dokumenata`, `...preuzimanja`, `...filmova`, `...slika`, `...muzike`
- Screenshot dependency:
  - `<imagedata fileref="paths.png" format="PNG"/>`
- Behavior note:
  - On `Primeni` (Apply), user can move contents to new folder or switch path without moving files.

**Dependencies**
- KDE documentation toolchain compatible with KDE DocBook DTD.
- Entity/language infrastructure that resolves `&language;`.
- Local image asset `paths.png`.
- Runtime semantics tied to Plasma/KControl “Paths” settings UI.

**Integration role**
Serves as localized help content for the KControl/Plasma Paths module, aligning UI labels and expected folder behavior for Serbian Latin users in KDE Help/System Settings docs.

**Risks / maintenance concerns**
- Version drift: content targets Plasma 5.7; current UI/options may differ in newer Plasma.
- Terminology consistency risk across locales (`površ/površi` forms and style variants) may affect clarity.
- Screenshot staleness risk if UI changed.
- If entity/language wiring changes, `lang="&language;"` resolution could break localization output.

**Study notes**
- Cross-check each documented path against current XDG user-dir behavior and current Plasma module fields.
- Compare with source (likely English) and other `po/*/docs/kcontrol/paths/index.docbook` files for translation parity.
- Verify whether autostart description still matches current startup mechanism and folder conventions.

