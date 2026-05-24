# Research: sources/desktop/plasma-workspace/po/pt/docs/kcontrol/componentchooser/index.docbook

Source group: `group-012944-73370bf0c3a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/pt/docs/kcontrol/componentchooser/index.docbook`

- **Purpose**: Portuguese DocBook help page for KDE System Settings “Default Applications” (`default-components`) module. It explains that users can choose default apps for common tasks (email, file manager, terminal, web browser) so KDE apps invoke consistent handlers.
- **Important symbols/configuration**:
  - Doc type: KDE DocBook XML V4.5 variant (`dtd/kdedbx45.dtd`).
  - Language setup via entity switch (`<!ENTITY % Portuguese "INCLUDE">`) and `lang="&language;"`.
  - Article metadata: title, author, translator credit, date `2017-01-10`, release `Plasma 5.8`, keywords.
  - KDE entities used in text: `&kde;`, `&etc;`.
  - Module id: `id="default-components"`.
- **Dependencies**:
  - KDE documentation toolchain that resolves KDE DocBook DTD/entities.
  - Localized docs structure under `po/pt/docs/...` (translation layer).
- **Integration role**:
  - User-facing documentation for the Component Chooser KCM in Plasma Workspace.
  - Provides localized UX guidance aligned with settings categories shown in the UI.
- **Risks / maintenance concerns**:
  - **Staleness risk**: references Plasma 5.8-era UI and category names; current UI/options may differ.
  - **Translation drift**: Portuguese strings can diverge from upstream English source after feature/UI changes.
  - **Terminology consistency**: component names should stay synchronized with actual translated UI labels.
- **Study notes**:
  - Treat this file as **documentation/localization**, not behavior-defining logic.
  - For functional analysis, pair with the KCM implementation and current English docs to detect renamed/added default-component types.

