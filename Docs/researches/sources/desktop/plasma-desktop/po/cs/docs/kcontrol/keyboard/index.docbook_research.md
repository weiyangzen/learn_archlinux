# Research: sources/desktop/plasma-desktop/po/cs/docs/kcontrol/keyboard/index.docbook

Source group: `group-011987-ba7400ef3c14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/cs/docs/kcontrol/keyboard/index.docbook`

### Purpose
Czech-language DocBook help page for Plasma’s Keyboard settings module (`article id="keyboard"`). It documents user-facing behavior for three tabs: **Hardware**, **Layouts**, and **Advanced**.

### Important symbols/configuration
- Doc metadata:
  - `<!DOCTYPE ... kdedbx45.dtd>` (KDE DocBook 4.5 variant)
  - Internal entities include `% Czech "INCLUDE"` and `lang="&language;"`
  - `<date>2026-01-27</date>`, `<releaseinfo>Plasma 5.21</releaseinfo>`
- Structural anchors used by help/navigation:
  - `<sect1 id="hardware">`
  - `<sect1 id="layouts">`
  - `<sect1 id="advanced">`
- UI option vocabulary captured as localized labels (`<guilabel>`), including:
  - Keyboard model, NumLock on startup
  - Held-key behavior (accent popup / do nothing / key repeat)
  - Repeat delay/speed + test area
  - Layout indicator, switching policy, switching shortcuts
  - Layout list management, “auxiliary layouts” concept
  - Advanced XKB options toggle

### Dependencies
- KDE documentation toolchain expecting KDE DocBook DTD (`dtd/kdedbx45.dtd`) and shared entities (authors/language placeholders).
- Plasma System Settings keyboard module UI text model (this file mirrors configurable options and wording).
- External runtime concepts referenced in content:
  - **X.org/X11** and **XKB**
  - Freedesktop XKeyboardConfig reference URL

### Integration role
Acts as localized in-app/manual documentation for Czech users of Plasma keyboard settings. It binds UI labels and behaviors to explanatory text, so it must stay aligned with current module options and backend behavior.

### Risks
- **Version drift:** metadata says date 2026 but release info says Plasma 5.21 (older), suggesting potential stale mapping.
- **Backend scope mismatch:** text is heavily X.org/X11-centric; may be incomplete or misleading in non-X11 contexts.
- **Behavioral assertions may age:** limits like “X.org allows switching only 4 layouts” and auxiliary-layout details can change with platform/module updates.
- **Localization consistency risk:** many specific labels/options; UI rename changes can break doc-to-UI correspondence.

### Study notes
- Treat this file as a **localization + UX contract**: section IDs and guilabel strings are key anchors.
- For maintenance, compare this doc against current keyboard KCM tabs/options first, then validate backend-specific claims (X11/XKB vs current session behavior).
- Useful review checklist: metadata freshness, label parity, shortcut-policy explanations, and auxiliary-layout limit statements.

