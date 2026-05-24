# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/paths/index.docbook

Source group: `group-012173-d1613de92a7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/paths/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook help page for the Plasma System Settings/KControl **Paths/Locations** module.
- Explains what each configurable user folder path does and what happens when paths are changed.

**Important symbols/configuration**
- Doc type and entities:
  - KDE DocBook variant DTD: `dtd/kdedbx45.dtd`
  - Language toggle via entity block: `% Dutch "INCLUDE"` and `lang="&language;"`
- Document metadata:
  - `article id="paths"`
  - `date: 2021-09-05`
  - `releaseinfo: Plasma 5.22`
  - Keywords include Plasma/KControl/desktop/paths/system settings.
- UI terms documented:
  - `Pad naar Bureaublad`, `Pad naar Documenten`, `Downloadpad`, `Pad naar video's`, `Pad naar Afbeeldingen`, `Pad naar Muziek`
  - Apply flow: `Toepassen` triggers move-vs-keep-files choice dialog.
- Media reference:
  - Screenshot file `paths.png` (`imagedata fileref="paths.png"`).

**Dependencies**
- KDE DocBook toolchain and shared entities (`&plasma;`, `&kde;`, `&Freek.de.Kruijf;`, `&language;`).
- Screenshot asset `paths.png` must exist in expected doc resource path.
- Tied to localized documentation infrastructure under `po/nl/docs`.

**Integration role**
- User-facing localized documentation for Plasma’s folder-path settings UI.
- Bridges UI labels and expected behavior (default folder usage, apply behavior, migration choice) for Dutch-speaking users.

**Risks / maintenance concerns**
- Version drift risk: text targets Plasma 5.22; behavior/labels may have changed in later Plasma versions.
- Localization consistency risk: translated labels must match actual UI strings exactly to avoid user confusion.
- Functional caveat explicitly documented: auto-mounted-at-login drives are not valid persistent path targets and will revert on Plasma restart; this needs to stay aligned with real behavior.

**Study notes**
- Core semantic model is “default directories used by file dialogs/workflows” plus optional content migration when path changes.
- The restart-revert note is operationally important and likely a common support issue; good candidate for cross-checking against current module behavior during validation.

