# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/mouse/index.docbook

Source group: `group-012273-64e9c1b025d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/mouse/index.docbook`

- **Purpose**
  - Slovenian DocBook help article for KDE Plasma System Settings mouse/pointer module (`article id="mouse"`).
  - Describes user-facing behavior of pointer-device settings (mouse/trackball/touchpad-like devices), not implementation code.

- **Important symbols / configuration**
  - Doc metadata: `date` = `06.04.2021`, `releaseinfo` = `Plasma 5.21`.
  - Localization wiring:
    - DOCTYPE: KDE DocBook 4.5 variant (`dtd/kdedbx45.dtd`).
    - Entities: `% Slovenian "INCLUDE"` and `lang="&language;"`.
    - Translator credit: Andrej Vernekar.
  - Settings documented in Slovenian:
    - Left-handed button swap.
    - Emulate middle-click via left+right.
    - Pointer speed.
    - Pointer acceleration (`Standardni` vs `Brez`).
    - Reverse scroll direction.
  - Cross-module note: single/double click behavior moved to Workspace module (`help:/kcontrol/workspaceoptions/index.html`), with note referencing Plasma 5.13.

- **Dependencies**
  - KDE documentation toolchain and entity set (`&systemsettings;`, `&plasma;`, `&MMB;`, author entities).
  - Help center URI resolution for `help:/...` links.
  - Upstream/base documentation structure this translation mirrors.

- **Integration role**
  - Ships as Slovenian localized help content for Plasma desktop docs under `po/sl/docs/...`.
  - Supports in-app help and consistency of UI explanation for Slovenian users in System Settings.

- **Risks / maintenance concerns**
  - Version drift risk: text references Plasma 5.13/5.21; UI location/labels may have changed in newer Plasma.
  - Translation drift risk if source English docs changed and Slovenian file was not refreshed.
  - Internal help link could become stale if module path/naming changes.

- **Study notes**
  - Verify against current upstream English `kcontrol/mouse` doc for semantic parity.
  - Check whether current Plasma still exposes the same labels/options in Slovenian UI.
  - Validate `help:/kcontrol/workspaceoptions/index.html` still resolves in current docs build/runtime.

