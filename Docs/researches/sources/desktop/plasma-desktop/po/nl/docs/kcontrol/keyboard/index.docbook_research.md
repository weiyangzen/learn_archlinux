# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/keyboard/index.docbook

Source group: `group-012170-0066a9511d53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/keyboard/index.docbook`

### Purpose
Dutch DocBook user documentation for KDE Plasma’s Keyboard settings module (`Systeeminstellingen`), describing how keyboard behavior is configured across three tabs: `Hardware`, `Indelingen` (Layouts), and `Geavanceerd`.

### Important Symbols / Configuration
- Doc metadata:
  - `article id="keyboard"`, language via entity include (`<!ENTITY % Dutch "INCLUDE">`, `lang="&language;"`)
  - `<date>2020-12-05</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`
- Key UI settings documented:
  - Hardware: keyboard model, NumLock on Plasma startup, key hold behavior (accent popup / do nothing / repeat), repeat delay/speed, test area.
  - Layouts: tray indicator (`ISO`/flag), switching policy (application/window/global/desktop), switching shortcuts (X.org-handled vs Plasma-handled), layout add/remove/order, reserve layouts.
  - Advanced: enable keyboard options and configure XKB-related special key options.
- External reference:
  - Freedesktop XKeyboardConfig page link.

### Dependencies
- KDE DocBook toolchain and DTD: `kdedbx45.dtd` (KDE DocBook 4.5-based variant).
- KDE documentation entities/macros (`&plasma;`, author entities, `&GUI;`, etc.).
- Runtime concepts depend on X11/X.org and XKB behavior (as documented textually).

### Integration Role
- Part of localized help content under `po/nl/docs`, supplying Dutch end-user docs for the keyboard KCM.
- Bridges Plasma UI options to user-facing explanations, including behavior limits tied to X server capabilities.

### Risks / Maintenance Concerns
- Version drift risk: text is tied to Plasma `5.21`; current UI/behavior may differ in newer Plasma.
- Platform scope risk: strongly X11/X.org-centric wording may be incomplete for non-X11 sessions.
- Localization quality risk: minor wording/typo issues (for example inconsistent capitalization/spelling) may reduce clarity.
- Technical-limit statements (for example layout-count constraints) may become outdated if backend behavior changes.

### Study Notes
- Good reference for mapping keyboard KCM UI labels to user mental model in Dutch.
- Useful for identifying where logic is split between X.org-handled shortcuts and Plasma-handled shortcuts.
- Reserve-layout explanation is important for understanding workaround patterns around documented X.org layout-switching limits.

