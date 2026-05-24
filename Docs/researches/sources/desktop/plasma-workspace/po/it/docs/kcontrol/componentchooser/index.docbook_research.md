# Research: sources/desktop/plasma-workspace/po/it/docs/kcontrol/componentchooser/index.docbook

Source group: `group-012860-4c22798621d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/it/docs/kcontrol/componentchooser/index.docbook`

**Purpose**
- Italian DocBook user documentation for KDE Plasma’s “Default Applications” (`default-components`) System Settings module.
- Explains why shared default handlers matter and how users select preferred apps for common tasks.

**Important symbols / configuration**
- Doc type and toolchain binding: `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`.
- Localization toggles/entities:
  - `%Italian "INCLUDE"` and `lang="&language;"` indicate language-entity-driven localization.
  - Uses shared KDE entities like `&kde;`, author/mail entities (`&Burkhard.Lueck;` etc.).
- Metadata:
  - `<date>2022-01-12</date>`, `<releaseinfo>Plasma 5.24</releaseinfo>`.
  - Keywords target KDE/System Settings/component discoverability.
- UI content enumerates configurable component types:
  - Web browser, file manager, mail client, terminal emulator, map, call dialer/composer.
- Interaction guidance includes selecting from combo box and using **Altro...** to open **Scegli applicazione**.

**Dependencies**
- KDE DocBook DTD (`kdedbx45.dtd`) and entity infrastructure.
- KDE documentation build/localization pipeline (`po/it/docs/...`).
- Upstream/source-language doc structure for synchronization.

**Integration role**
- Acts as localized end-user help text for the Component Chooser KCM in Plasma System Settings.
- Connects UI labels/actions to expected behavior for choosing default handlers used by multiple KDE apps.

**Risks**
- Version drift: text is tied to Plasma 5.24; current UI/options may differ.
- Translation drift: label/term mismatches can appear if upstream strings changed.
- Terminology ambiguity (e.g., map/call composer wording) may not match current product naming.

**Study notes**
- Compare with the canonical English `index.docbook` for translation parity and missing updates.
- Verify current KCM exposes the same component categories and button labels.
- Check whether “Map” and “Call composer” features are still present or renamed in newer Plasma docs/UI.

