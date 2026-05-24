# Research: sources/desktop/plasma-workspace/po/de/docs/kcontrol/componentchooser/index.docbook

Source group: `group-012756-44e024722286`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/de/docs/kcontrol/componentchooser/index.docbook`

**Purpose**
- German DocBook help page for KDE Plasma’s “Standard-Komponenten” (default applications/component chooser) settings module.
- Explains what components are and how users select defaults (browser, file manager, mail client, terminal emulator).

**Important symbols / configuration**
- Doc type and KDE doc toolchain hook: `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`.
- Language entity switch:
  - `<!ENTITY % German "INCLUDE">` (comment says language is changed here).
- Article metadata:
  - `id="default-components"`, `<title>Standard-Komponenten</title>`
  - `<date>2021-04-06</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
  - KDE/system settings keywords.
- UI text references:
  - Component list (Webbrowser, Dateiverwaltung, E-Mail-Programm, Terminal-Emulator).
  - Action path with `<guimenuitem>Andere...</guimenuitem>` and dialog `<guilabel>Anwendung auswählen</guilabel>`.

**Dependencies**
- KDE DocBook variant DTD (`kdedbx45.dtd`).
- KDE entity set/macros (`&kde;`, author entities like `&Burkhard.Lueck;`), likely defined in shared KDE docs infrastructure.
- Depends on corresponding UI behavior in component chooser module (for terminology match).

**Integration role**
- Localized end-user documentation consumed by KDE help/doc generation for Plasma Workspace settings.
- Provides German-language guidance aligned with component chooser UI flows.

**Risks / maintenance concerns**
- Version tag is Plasma 5.20; UI labels/options may drift in newer Plasma versions.
- Translation/UI mismatch risk (exact strings like “Andere...” / “Anwendung auswählen”).
- Small text quality risk: one paragraph lacks terminal punctuation and has dense sentence structure.

**Study notes**
- Compare against the source (likely English) doc to verify semantic parity and detect drift.
- Validate current module still exposes the same four component categories and manual app-selection flow.
- If updating, keep DocBook entity/style conventions intact to avoid build/doc rendering issues.

